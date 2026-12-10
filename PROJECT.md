# PROJECT.md — ADDF
## Purpose
Make human-directed AI development portable, understandable and lightweight for new and existing software/game projects.
## Requirements
Five core Markdown files, one file per actual sprint, self-contained offline bootstrap, collaborative exploration, questions and source-based research, rolling planning, human approval and acceptance, truthful verification and cross-model handoffs. No mandatory scripts, dependencies, agents, session restarts or fixed sprint duration.
## Scope
Core protocol, documentation, website and optional AI tool catalog.
## Decisions
Use four fluid activities (Explore, Research, Design, Develop), revision-bound sprint approval and a flexible roadmap. ADDF_BOOTSTRAP.md is the single canonical distribution source; extract individual templates for website downloads, not separate tracked copies. Root project memory is for maintaining ADDF itself. Eight canonical guides in docs/ generate the website and manual; worked examples live in docs/examples.md and share the generated contract. Existing public guide URLs remain aliases to the consolidated guides. UPGRADES.md tracks proposed improvements separately from current behavior.
## Reserved catalog files
Preserve research/ai-tools.csv and research/ai-tools.md at these exact paths on main and ADDF_light_games, along with the maintenance procedure. The daily agent may update catalog content under its existing authorization. Framework changes must not relocate, delete or replace catalog data.
