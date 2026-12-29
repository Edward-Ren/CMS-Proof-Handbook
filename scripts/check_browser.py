"""Render every revision page and exercise mobile/UI behaviour, locally or live."""
import functools
import http.server
import json
import sys
import threading
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "_pdf_pages" / "qa-deps"))
from playwright.sync_api import sync_playwright
from check_handbook import nav_paths
import yaml


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    output = ROOT / "_pdf_pages" / "revision"
    output.mkdir(parents=True, exist_ok=True)
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    sources = list(nav_paths(config["nav"]))
    server = None
    live = len(sys.argv) > 1
    if live:
        base = sys.argv[1].rstrip("/") + "/"
    else:
        handler = functools.partial(QuietHandler, directory=str(ROOT / "site"))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = "http://127.0.0.1:%s/" % server.server_port
    results = []
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(
                executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                headless=True,
            )
            context = browser.new_context(viewport={"width": 1365, "height": 900})
            page = context.new_page()
            for source in sources:
                slug = source[:-3] + "/"
                if source.endswith("index.md"):
                    slug = source[:-8]
                url = urljoin(base, slug)
                errors = []
                def on_error(error):
                    errors.append(str(error))
                page.on("pageerror", on_error)
                response = page.goto(url, wait_until="networkidle", timeout=60000)
                assert response and response.status == 200, ("HTTP", url)
                assert "CMS Revision Handbook" in page.title(), ("Old site", url)
                page.wait_for_function(
                    "() => window.MathJax && MathJax.startup && MathJax.startup.document",
                    timeout=30000,
                )
                page.evaluate("() => MathJax.startup.promise")
                page.wait_for_function(
                    "() => [...document.querySelectorAll('.md-content .arithmatex')]"
                    ".every(e => e.querySelector('mjx-container'))", timeout=15000
                )
                data = page.evaluate(r"""() => {
                    const c = document.querySelector('.md-content');
                    const copy = c.cloneNode(true);
                    copy.querySelectorAll('mjx-container,script,style').forEach(e => e.remove());
                    return {
                        formulas: c.querySelectorAll('.arithmatex').length,
                        rendered: c.querySelectorAll('.arithmatex mjx-container').length,
                        mathErrors: [...c.querySelectorAll(
                            'mjx-merror,[data-mjx-error],mjx-mtext[style*="color: red"]'
                        )].map(e => e.textContent),
                        rawTeX: (copy.textContent.match(/\\(?:[a-zA-Z]+|[\[\]()])/g) || []),
                        badRows: [...c.querySelectorAll('table')].flatMap(t => {
                            const n = t.querySelectorAll('thead th').length;
                            return [...t.querySelectorAll('tbody tr')]
                                .filter(r => r.children.length !== n).map(r => r.textContent);
                        }),
                        details: c.querySelectorAll('details').length,
                        nav: [...document.querySelectorAll('.md-nav--primary a[href]')]
                            .map(a => new URL(a.href).pathname).filter(x => !x.includes('#')),
                    };
                }""")
                data.update(source=source, status=response.status, jsErrors=errors)
                assert data["formulas"] == data["rendered"], data
                assert not data["mathErrors"] and not data["rawTeX"] and not data["badRows"], data
                for detail in page.locator(".md-content details").all():
                    summary = detail.locator("summary").first
                    summary.click()
                    assert detail.get_attribute("open") is not None, source
                    summary.click()
                    assert detail.get_attribute("open") is None, source
                for width in (360, 390):
                    page.set_viewport_size({"width": width, "height": 844})
                    overflow = page.evaluate(
                        "() => document.documentElement.scrollWidth > innerWidth + 1"
                    )
                    if overflow:
                        data["overflowElements"] = page.locator(".md-content *").evaluate_all(
                            "(es) => es.filter(e=>e.getBoundingClientRect().right>innerWidth+1)"
                            ".slice(0,12).map(e=>[e.tagName,e.className,e.textContent.slice(0,100)])"
                        )
                    assert not overflow, (width, data)
                if source in ("concepts/adjunctions.md", "examples/distributions.md",
                              "theorems/fixed-points.md", "lecture12/extensions.md"):
                    page.screenshot(path=str(output / (("live-" if live else "local-")
                                                       + source.replace("/", "-") + ".png")))
                page.set_viewport_size({"width": 1365, "height": 900})
                assert not errors, data
                # Main navigation must contain every new page, with no legacy paths.
                expected = []
                for s in sources:
                    suffix = s[:-8] if s.endswith("index.md") else s[:-3] + "/"
                    from urllib.parse import urlsplit
                    expected.append(urlsplit(urljoin(base, suffix)).path)
                assert set(expected).issubset(set(data["nav"])), ("Navigation missing", source)
                del data["nav"]
                page.remove_listener("pageerror", on_error)
                results.append(data)
                print(json.dumps(data), flush=True)

            # Start interaction checks at the top of a fresh page after the
            # viewport/scroll tests; wait for the worker's explicit ready state.
            page.close()
            page = context.new_page()
            page.goto(urljoin(base, "quick/checklist/"), wait_until="networkidle")
            page.wait_for_function(
                "() => !document.querySelector('.md-search-result__meta')"
                ".textContent.includes('Initializing')", timeout=30000
            )
            # Dark mode changes the actual palette, then preserve it across navigation.
            page.get_by_title("Switch to dark mode", exact=True).click()
            assert page.locator("body").get_attribute("data-md-color-scheme") == "slate"
            page.screenshot(path=str(output / ("live-dark.png" if live else "local-dark.png")))
            # Search indexes the replacement content.
            search = page.locator('input[data-md-component="search-query"]')
            search.click()
            # Use keyboard events so Material's search worker receives the
            # same input sequence as a user typing in the field.
            search.press_sequentially("Kleisli", delay=50)
            page.wait_for_function(
                "() => document.querySelector('.md-search-result__list').textContent"
                ".includes('Kleisli')", timeout=30000
            )
            page.keyboard.press("Escape")
            page.set_viewport_size({"width": 390, "height": 844})
            # Start at Home so the drawer opens at its root, not the current
            # page's nested table-of-contents panel.
            page.goto(base, wait_until="networkidle")
            page.locator('.md-header label[for="__drawer"]').click()
            assert page.locator("#__drawer").is_checked()
            link = page.locator('.md-nav--primary a[href$="foundations/functions/"]')
            page.locator('.md-nav--primary label.md-nav__link').filter(
                has_text="Foundations"
            ).click()
            link.click()
            page.wait_for_url("**/foundations/functions/")
            assert page.locator("body").get_attribute("data-md-color-scheme") == "slate"
            browser.close()
    finally:
        if server:
            server.shutdown()
    report = {"result": "PASS", "live": live, "pages": len(results),
              "formulas": sum(x["formulas"] for x in results),
              "expandable_sketches": sum(x["details"] for x in results),
              "mobile_widths": [360, 390], "dark_mode_search_navigation": "PASS",
              "results": results}
    (output / ("live-results.json" if live else "local-results.json")).write_text(
        json.dumps(report, indent=2), encoding="utf-8"
    )
    print(json.dumps({k: v for k, v in report.items() if k != "results"}), flush=True)


if __name__ == "__main__":
    main()
