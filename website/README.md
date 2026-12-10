# ADDF website

Node.js 22 builds the static site with `node website/build.mjs` from the repository root; no package installation is required. ADDF_BOOTSTRAP.md is the canonical contract and template source; docs/ is the canonical guide source. The build extracts five core templates and the sprint template into website/dist/templates/, generates the manual, and checks generated links and example memory files. GitHub Pages publishes only website/dist/. Never edit generated downloads.
