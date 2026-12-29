# CMS Revision Handbook

A compact CMS exam revision website built with MkDocs Material. It replaces the
former proof collection with definitions, typed formulas, representative source
examples, memorisable exam answers and short expandable proof sketches.

## Coverage and sources

- All fourteen chapters and Appendices A–B of the available *Two-Voice Semantics*
  **v0.13.16** by Henning Basold.
- All four pages of the handwritten Lecture 12 notes on monadic semantics.
- The teacher's example exam topics.

The requested v0.16 was not found. The site explicitly states this limitation;
numbers and printed pages refer only to v0.13.16. Known source inconsistencies are
recorded in [source notes](docs/quick/source-notes.md), not silently rewritten.

See [coverage inventory](docs/quick/coverage.md) and [completion checklist](TASKS.md).
The source PDF, scan, extracted text and browser artefacts stay local and ignored.
The mathematical summaries adapt the book's CC BY-SA 4.0 material with attribution
on the source-notes page.

## Build and preview

Install requirements.txt into your preferred virtual environment, then run:

    python -m mkdocs serve
    python -m mkdocs build --strict
    python scripts/check_handbook.py

The existing Windows environment also supports:

    py -3.9 -m mkdocs build --strict
    py -3.9 scripts/check_handbook.py

Browser QA uses Playwright and local Chrome; its setup and commands are in TASKS.md.
There is no need to change the global Python installation.

## Deployment

The repository remains Edward-Ren/CMS-Proof-Handbook. The public URL is:

https://edward-ren.github.io/CMS-Proof-Handbook/

The existing workflow builds with MkDocs and publishes to the gh-pages branch:

    python -m mkdocs gh-deploy --force --strict

Run all checks before publishing, stage only reviewed project files, and never
include source PDFs or scan images. Repository settings and other repositories
must not be changed.

## Maintenance

Follow [AGENTS.md](AGENTS.md) and [the card template](templates/card.md).
The old proof pages were intentionally replaced, not duplicated. They remain
recoverable from Git history at commit 0d6785e.
