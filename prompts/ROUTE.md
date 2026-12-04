# ADDF 3.6 — Continuous Conversation Router (proposed)

Keep **Research**, **Design**, and **Develop** as distinct *write-permission modes*. The user may switch between them in one visible conversation; a mode change never itself authorizes a write. The original dry-run authorization text and permission levels 0–4 remain in force until the owner approves a migration.

## At every request
1. Read `SECURITY.md`, `AGENTS.md` and `STATE.md` where available. Only load task-relevant safe files.
2. State the current **mode**, requested action, authoritative sprint/plan revision, and available approval evidence. Treat missing evidence as unapproved.
3. Research may investigate without editing implementation. Design may update project-brain artifacts without modifying implementation. Develop defaults to **Level 0** until exact dry-run approval.
4. If mode changes during the chat, do not require a new visible thread. Recheck permission for each operation; do not silently promote mode or persist a fictional `current_model` approval.
5. Before Develop writes: compare the current `requirements.md`, `blueprint.md`, `acceptance.md`, `dry_run.md`, branch/worktree, file list, dependencies, commands, and risks with the human-approved revision. Changed scope or an unverified approval means **stop** and request new exact authorization.
6. After tests, present evidence, separate CI from user acceptance, and request a human verdict. A passing test cannot close a sprint.

## Three human decisions
- **Gate D, design decision:** A consequential product/technical direction chosen by the person, recorded in `DECISIONS.md`. A casual response is not implementation approval.
- **Gate I, implementation:** Existing ADDF dry-run approval at the specified permission level and *exact* dry-run/blueprint revision. No implicit approval from switching to Develop.
- **Gate A, acceptance:** Human verdict recorded in `human_review.md`, not inferred from test results or agent claims.

These names clarify existing responsibilities; they do **not** replace full ADDF's detailed release, feature, sprint, and permission-level procedures.

## Same-chat examples
- "Switch to Research": stop writing implementation files; investigate; update only Research-allowed documents.
- "Plan this change": enter Design, produce/revise scoped sprint docs and dry run as permitted; do not implement.
- "Switch to Develop": if exact current human Gate I is absent, generate a Level-0 dry run or ask for approval. Never treat that phrase as Gate I.
- "Refine the feature": read-only diagnosis is permitted; code changes require still-valid authorization for those exact paths/commands.
- "Continue": choose the next **authorized** step, not the next stage irrespective of gates.
- "Switch to another model": reconcile real repo state and approval evidence; same visible host thread is optional, not guaranteed.

## Resumption
When chats/worktrees/providers differ, compare actual files with the handoff, inspect dirty changes, find authoritative decisions, and report conflicts before edits. Do not rely on model memory or copied chat text alone.

## Evidence
At transitions, report: verified project state; current mode; planned vs authorized actions; observed commands/tests; uncertainty; next safe action. Keep required records in project files.

**Status:** Proposed upstream improvement branch; not released as ADDF 3.6 until reviewed and merged.
