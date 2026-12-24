# CMS Proof Handbook

An exam revision handbook for Computational Models and Semantics. It contains
only the exercises requested by the owner, with textbook wording preserved and
proofs written with explicit types.

The local PDF \`two-voice-semantics-0.13.16.pdf\` (v0.13.16) is authoritative
for exercise wording and printed page numbers. It is excluded from Git and from
the generated site.

## Local use

\`\`\`cmd
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
mkdocs serve
\`\`\`

Build the site with:

\`\`\`cmd
mkdocs build --strict
\`\`\`

The public site is
\`https://edward-ren.github.io/CMS-Proof-Handbook/\`.

## Adding an exercise

Read \`AGENTS.md\` and the local textbook first. Add only an explicitly requested
exercise, preserve its original question, verify its printed page, and follow
the template in \`templates/exercise.md\`. Do not publish the textbook PDF.
