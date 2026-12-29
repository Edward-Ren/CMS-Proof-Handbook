# CMS Revision Handbook maintenance rules

The owner requested a complete revision-handbook refactor. The previous long-proof
page structure is superseded; do not restore duplicate legacy exercise pages.

- Read TASKS.md before resuming work. Preserve completed changes and record results.
- Consult actual local sources before adding mathematics. Never invent references.
- The available textbook is D:\CMS_proof\two-voice-semantics-0.13.16.pdf,
  version v0.13.16. Requested v0.16 is unavailable; never relabel this PDF.
- Lecture 12 is a separate four-page handwritten scan, with independent numbering.
- Distinguish printed textbook pages from PDF viewer pages (offset +10 here).
- Use compact cards: Definition, Notation and Types, Laws or Conditions, Concrete
  Example, Exam Answer, and optional expandable 3–6-step Proof Sketch.
- Omit unnecessary labels; keep long formal derivations out of default reading.
- Preserve substantive learning points: types, fibres, support, mass, pointwise
  equality and both levels of naturality.
- Definitions, conditions and examples must trace to reviewed course material.
  Label source inconsistencies separately; do not silently repair original questions.
- When quoting an original question, preserve it exactly. Clearly label summaries.
- Keep the seven-section revision navigation, search, dark mode and compact mobile
  layout. Use the existing GitHub repository and Pages URL.
- Use MathJax delimiters with blank lines around display blocks. In Markdown
  tables use \lvert, \rvert or \mid, never raw vertical bars inside formulas.
- Never put PDFs, scans, source extractions, environments or temporary files in docs
  or Git. Build output must contain only website material.
- Run mkdocs build --strict, static checks and browser QA for all changed pages.
  A successful build alone does not prove that MathJax rendered.
- Update docs/quick/coverage.md and docs/quick/source-notes.md as sources change.
- Deploy only when requested, using the existing MkDocs gh-deploy workflow.
