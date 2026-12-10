# AGENTS.md — ADDF repository maintenance

This repository maintains ADDF itself. The sole canonical distributed operating contract and templates are embedded in [ADDF_BOOTSTRAP.md](ADDF_BOOTSTRAP.md).

## Before acting
Read the complete embedded **AGENTS.md** section of ADDF_BOOTSTRAP.md as the operating contract for this repository, then read root PROJECT.md and STATE.md and relevant questions, research and sprint records. Do not execute bootstrap installation here. If the canonical contract is unavailable, stop and report the blocker. The canonical activities are Explore, Research, Design and Develop; enter or revisit them as needed. The human owns intent and approval; do not implement without authorization.

## Repository-specific boundaries
- Root PROJECT.md, STATE.md, QUESTIONS.md and RESEARCH.md are ADDF's own project memory, not distribution templates. UPGRADES.md is the maintainer backlog.
- Edit distributed rules and templates only in ADDF_BOOTSTRAP.md. Website downloads are generated from it; docs/ supplies the explanatory guides. Worked example records are embedded in docs/examples.md and reference the same generated contract. Maintain eight canonical guides; preserve existing public URL aliases.
- **Reserved catalog paths on both main and ADDF_light_games:** research/ai-tools.csv and research/ai-tools.md. Do not delete, rename, relocate, overwrite from stale snapshots or reset their contents during framework work. Preserve the catalog procedure at prompts/research/daily-ai-tool-discoveries.md. The separately authorized daily catalog agent may continue to maintain and submit the two catalog files on both branches; this does not authorize unrelated changes.
- OLD/ is excluded from active agent context and website builds; access only at the operator's explicit request. Protect other branches and unrelated work.
- Do not load secrets, credentials, private keys, environment files or operator-excluded paths. Do not push, publish, install dependencies or perform destructive actions without authorization.
