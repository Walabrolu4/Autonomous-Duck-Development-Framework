# ADDF website

Node.js 22 builds the static site with `node website/build.mjs` from the repository root; no package installation is required. ADDF_BOOTSTRAP.md is the canonical contract and template source; docs/ contains eight canonical guides, including one worked-examples guide. The build extracts five core templates and the sprint template into website/dist/templates/, generates the manual, and checks generated links and the sixteen embedded example records and existing guide URL aliases. GitHub Pages publishes only website/dist/. Never edit generated downloads.
