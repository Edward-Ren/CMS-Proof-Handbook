# Revision refactor: resumable completion checklist

## Scope and evidence

- Working repository: D:\CMS_proof, origin Edward-Ren/CMS-Proof-Handbook.
- Recovery baseline for old proofs: 0d6785e. Do not reset the working tree.
- Request: replace proof collection with concise mobile revision cards; latest
  continuation explicitly requires deployment and live verification.
- Requested v0.16 is unavailable. Actual source is two-voice-semantics-0.13.16.pdf.
- Full source reading completed: all 171 PDF pages, including Chapters 1–14,
  appendices and reference/index pages. Main-text printed page = PDF page − 10.
- Scan read: D:\newapplication\scan_lecture_12.pdf, all four pages.
- Exam read: D:\newapplication\Example Exam Question.html\Example Exam Question.html.
- Source extractions, page images and browser dependencies live in ignored
  _pdf_pages. Do not add them or any textbook/scan to Git.

## Completed implementation

- [x] Inventory actual textbook chapters and lecture concepts.
- [x] Replace 22 legacy chapter/exercise pages, rewrite the homepage, remove the
  global proof controls and obsolete exercise template.
- [x] Create 37 revision pages: foundations, core concepts, mathematical examples,
  theorem cards, proof patterns, Lecture 12 and quick revision.
- [x] Retain requested exercise concepts: Essential Problems 2.3(b–e) and
  3.4(a–c), E3.8,
  E3.10, Problems 2.3, 3.4, 5.2(a–e),
  6.1, Kleene, adjunction characterisations and the supplied exam topics.
- [x] Record source inconsistencies separately; do not silently change questions.
- [x] Replace navigation, rename the site and preserve existing repository/URL.
- [x] Update mobile CSS, keep dark mode and search, preserve MathJax bracket macros.
- [x] Update README, AGENTS and card template.
- [x] Final strict build passes (2026-12-30) after the last notation and test edits.

## Verification and release still to complete

- [x] Static audit: all Markdown pages in navigation, no empty/duplicate pages,
  every internal target and anchor valid, source assets excluded.
- [x] Source-to-card coverage comparison and legacy replacement audit.
- [x] Academic prose audit and final mathematical review.
- [x] Browser QA: all 36 pages' math, tables, links and expandable sketches.
- [x] Mobile widths 360/390px and dark mode/search/navigation interaction.
- [x] Final mkdocs build --strict and static audit.
- [x] Review exact Git staging; commit and push source to main.
- [x] Deploy with py -3.9 -m mkdocs gh-deploy --force --strict.
- [x] Confirm GitHub Pages build and live browser verification.
- [x] Report source limitation, completed work, checks and public URL.

## Legacy replacements

| Removed group | Replacement |
|---|---|
| categories | concepts/categories, examples/categories |
| functors/distribution, opposite-category | foundations/probability, examples/distributions, examples/naturality |
| natural-transformations | concepts/functors, examples/naturality, examples/distributions |
| domain-theory/subdistributions and omega-cpo-subdistributions | foundations/probability, examples/distributions |
| domain-theory/kleene-fixed-point | concepts/domains, theorems/fixed-points, examples/iteration |
| adjunctions | concepts/adjunctions, examples/adjoints, theorems/category-theory |
| monadic-semantics | lecture12/extensions, monads, kleisli, strength, effects |

These are intentional replacements, not missing copies. The coverage inventory
maps additional Chapters 1–14 and Appendices A–B to the new pages.

## Commands and test environment

- Build: py -3.9 -m mkdocs build --strict
- Static: py -3.9 scripts/check_handbook.py
- Browser: py -3.9 scripts/check_browser.py
- Live browser: py -3.9 scripts/check_browser.py https://edward-ren.github.io/CMS-Proof-Handbook/
- Existing Playwright 1.48.0 dependencies: _pdf_pages/qa-deps (ignored).
- Browser: C:\Program Files\Google\Chrome\Application\chrome.exe.
- Browser launching and Git/network writes may require the normal approval path.
  Never bypass denied approvals.
- Results and screenshots should be generated only under _pdf_pages/revision.

## Unresolved source limitations (reported, not invented)

- Requested v0.16 was not found; all verified references use v0.13.16.
- Subdistribution support-extension order does not make all pushforwards monotone.
- Strict product evaluation conflicts with the printed Chapter 13 product model.
- The sample exam does not specify the interpretation/type of its exp primitive.
- Countable-union proofs state their countable-choice convention.

## Verification record

- Static checks: 34 pages in navigation and search; 1,818 local links/assets;
  no source assets in docs or site.
- Prose audit: all 34 Markdown files checked with academic-humanizer audit.
  The only remove-type hits were the technical term "small step", retained.
  Table/source-line sentence-length hits were reviewed as formatting false positives.
- Browser first pass found raw display TeX inside two nested numbered proof lists.
  Corrected their Markdown indentation; full rerun required.
- Final local browser QA: 34 pages, 866 MathJax formula containers, 8 expandable
  proof sections, no mobile overflow at 360/390px; dark mode, search and drawer
  navigation passed.
- Final static audit before this addition: 34 pages, 1,818 local links/assets,
  34 search pages and no
  textbook or source assets.
- Final static audit after Problem 2.3: 35 pages, 1,925 local links/assets,
  35 search pages and no textbook or source assets.
- Previous deployment: source commit a24f320; gh-pages commit a347980; Pages
  API status built.
- Previous deployment: source commit f3e314d; gh-pages commit 21f3ac9; Pages
  API status built.
- Current deployment: source commit 1c7432a; gh-pages commit 318b18e; Pages API
  status built; live URL https://edward-ren.github.io/CMS-Proof-Handbook/.
- Current live browser QA: 36 pages, 1,101 formulas, 8 expandable proof sections,
  no mobile overflow at 360/390px; dark mode, search and drawer navigation pass.
- Essential Problem 2.3(b–e) browser QA: 113 formulas rendered on the new page;
  final handbook total is 35 pages and 982 formulas.
- Earlier Essential Problem 3.4(a–c) browser QA: 117 formulas rendered before
  restoring the repeated original-question stem.
- Final Problem 3.4 original-question correction browser QA: 119 formulas
  rendered on the new page; final handbook total is 36 pages and 1,101 formulas.
- Latest local static audit: 36 pages, 2,030 local links/assets, 36 search pages
  and no textbook or source assets.
- Latest local and live browser QA passed after deployment.
- Essential Exam Questions added: the exact first question from each official
  group (Adjunctions, Fixed Points, Extension Systems and Operational Semantics)
  is now in `quick/essential-exam-questions.md`; no second questions were added.
- Post-addition strict build: passed; static audit: 37 pages, 2,132 local
  links/assets, 37 search pages and no source assets.
- Post-addition browser QA: 37 pages, 1,188 rendered MathJax formulas, 8
  expandable proof sections, no mobile overflow at 360/390px; dark mode,
  search and drawer navigation passed.
