# ADDF website

A static site published through GitHub Pages. Node.js 22 builds the site without package installation. Run `node website/build.mjs` from the repository root to generate `website/dist/`, including the consolidated Markdown and HTML manual. Edit canonical guides in docs/ rather than generated files. The build checks embedded templates, documentation links, generated site links and example file presence. GitHub Pages publishes only generated output.
