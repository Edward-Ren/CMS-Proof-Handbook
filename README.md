# CMS Proof Handbook

This project is a personal mathematical proof handbook for the Computational Models and Semantics retake at Leiden University. It contains only the explicitly requested exercises from Henning Basold's *Two-Voice Semantics* and gives complete proofs intended for independent study.

## Contents

- Problem 2.3(b), “Probability Distribution Functor”
- Exercise E3.10(a), “Opposite Category Functor”

The local PDF `two-voice-semantics-0.13.16.pdf` is the authoritative source used to verify the exercise wording and printed page references. It is intentionally excluded from the generated site and from Git by `.gitignore`.

## Local installation

From Windows CMD, in the project directory, create and activate a virtual environment:

```cmd
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Local preview

Start the live-reloading development server:

```cmd
mkdocs serve
```

Open the address printed by MkDocs, normally `http://127.0.0.1:8000/`. Stop the server with `Ctrl+C`.

## Build

Build the static site into the ignored `site\` directory:

```cmd
mkdocs build --strict
```

The build checks navigation and Markdown configuration. MathJax is loaded in the browser from its CDN when a page is viewed.

## Future GitHub Pages deployment

The intended public site URL for this repository is `https://edward-ren.github.io/CMS-Proof-Handbook/`. After reviewing the site locally and creating the repository, deploy the generated site with:

```cmd
mkdocs gh-deploy --force
```

This command publishes the `site\` output to the `gh-pages` branch. Do not commit or deploy the textbook PDF. Configure the repository's GitHub Pages source to the `gh-pages` branch if GitHub has not selected it automatically.

## Adding an exercise

Read `AGENTS.md` and the local textbook first. Add one Markdown file per explicitly requested exercise, verify the original wording and printed page number, then add the page to the existing `nav` structure without changing completed exercises unnecessarily.
