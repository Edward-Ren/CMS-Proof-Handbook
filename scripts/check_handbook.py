"""Check built handbook, navigation, local links and source-asset exclusion."""
import json
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS, SITE = ROOT / "docs", ROOT / "site"


def nav_paths(items):
    for item in items:
        for value in item.values():
            if isinstance(value, list):
                yield from nav_paths(value)
            else:
                yield value


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.assets = set(), [], []
        html = path.read_text(encoding="utf-8")
        self.feed(html)
        article = re.search(r"<article\b[^>]*>(.*?)</article>", html, re.S)
        if article:
            prose = re.sub(
                r'<(?:span|div) class="arithmatex">.*?</(?:span|div)>',
                "", article.group(1), flags=re.S,
            )
            assert not re.search(r"\\[a-zA-Z]+", prose), ("Unrendered TeX in HTML", path)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
        if tag in {"script", "img"} and "src" in a:
            self.assets.append(a["src"])
        if tag == "link" and a.get("rel") == "stylesheet":
            self.assets.append(a["href"])


def check():
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    nav = list(nav_paths(config["nav"]))
    pages = sorted(p.relative_to(DOCS).as_posix() for p in DOCS.rglob("*.md"))
    assert sorted(nav) == pages, ("Navigation mismatch", set(nav) ^ set(pages))
    assert len(nav) == len(set(nav)), "Duplicate navigation entries"
    assert config["site_name"] == "CMS Revision Handbook"
    assert config["site_url"] == "https://edward-ren.github.io/CMS-Proof-Handbook/"
    contents = {}
    for rel in pages:
        content = (DOCS / rel).read_text(encoding="utf-8")
        assert content.startswith("# ") and len(content.split()) > 60, ("Empty page", rel)
        assert content not in contents, ("Duplicate content", rel, contents.get(content))
        contents[content] = rel
        assert "[[EVIDENCE:" not in content, ("Unfinished draft", rel)
        lines = content.splitlines()
        for i, line in enumerate(lines):
            if line.strip() in (r"\[", r"\]"):
                assert i == 0 or not lines[i - 1].strip() or line.strip() == r"\]", (
                    "Missing blank before display", rel, i + 1
                )
                if line.strip() == r"\]":
                    assert i + 1 == len(lines) or not lines[i + 1].strip(), (
                        "Missing blank after display", rel, i + 1
                    )
        for tex in re.findall(r"\\\((.*?)\\\)", content):
            assert "|" not in tex, ("Raw table separator in inline formula", rel, tex)

    for root in (DOCS, SITE):
        for path in root.rglob("*"):
            assert path.suffix.lower() not in {".pdf", ".docx", ".zip", ".pyc"}, (
                "Private/generated source asset", path
            )
            assert not any(x in path.parts for x in ("_pdf_pages", ".venv", "scans", "sources"))
    tracked = subprocess.check_output(
        ["git", "ls-files"], cwd=ROOT, text=True, encoding="utf-8"
    ).splitlines()
    assert not any(p.lower().endswith(".pdf") or p.startswith("_pdf_pages/") for p in tracked)
    parsed = {p.resolve(): Document(p) for p in SITE.rglob("*.html")}
    count = 0
    for path, doc in parsed.items():
        for href in doc.links + doc.assets:
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            if url.path.startswith("/"):
                prefix = urlsplit(config["site_url"]).path
                assert url.path.startswith(prefix), ("Unexpected absolute link", href)
                target = (SITE / unquote(url.path[len(prefix):])).resolve()
            else:
                target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if target.is_dir():
                target = target / "index.html"
            assert target.is_file(), ("Broken target", path.relative_to(SITE), href)
            if url.fragment and target in parsed:
                assert unquote(url.fragment) in parsed[target].ids, (
                    "Broken anchor", path.relative_to(SITE), href
                )
            count += 1
    search = json.loads((SITE / "search" / "search_index.json").read_text(encoding="utf-8"))
    indexed = {d["location"].split("#")[0] for d in search["docs"]}
    assert len(indexed) == len(pages), ("Search index incomplete", len(indexed), len(pages))
    print(json.dumps({"result": "PASS", "pages": len(pages), "local_links_and_assets": count,
                      "search_pages": len(indexed), "source_assets": 0}))


if __name__ == "__main__":
    check()
