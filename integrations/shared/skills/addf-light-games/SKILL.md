---
name: addf-light-games
description: Run human-led, game-development ADDF Light sprints through research, design, exact-plan approval, implementation, refinement, testing and human playtest acceptance. Use in a game project for new ideas, existing-project adoption, same-conversation mode switching, and safe model handoffs.
---

# ADDF Light Games — provider-neutral skill

This is the **canonical portable project skill**. Install one copy in the **game project's** `.agents/skills/addf-light-games/SKILL.md`. The same project-scoped skill is discoverable by Codex and Google Antigravity using their currently documented Agent Skills paths. Other assistants can use its prose if they can read the file; no provider, account, API key, T3 Code, Claude Code or OpenClaw is required for the **methodology**.

The game's `SECURITY.md`, `AGENTS.md`, verified `STATE.md` and actual sprint records are more authoritative than this generic skill. **Never treat a skill invocation as authorization.**

## Initialize from real project files

1. Read `SECURITY.md` **before other project material**; obey its excluded files and no-secret rules.
2. Read `AGENTS.md`, `STATE.md`, and only relevant `GAME.md`, `DECISIONS.md`, and `planning/BACKLOG.md`.
3. If `STATE.md` names an active sprint, read its exact `SPRINT.md`, `PLAN.md` and `REVIEW.md`. Verify actual branch, working directory/worktree, Git changes, tested artifacts and user approval records where possible.
4. Distinguish verified, proposed, inferred and unknown. If the game files are missing or incompatible with an existing project, propose a safe setup/migration rather than overwriting anything.

## Route within the *same visible conversation*

Use **Research → Design / Ideation → Implement → Refine → Acceptance** as five visible lifecycle stages. Planning is a Design procedure; it is **not** a new persisted lifecycle stage. The underlying capabilities are **Research**, **Design** and **Develop**.

- **Discover/Research:** ask one meaningful question at a time, compare options or investigate an unknown; do not modify implementation code/assets/dependencies/tests/deployment.
- **Design:** draft one small playable milestone, `AC-##` criteria and tradeoffs; get an **actual human Gate D** when a significant choice is required. Record that choice in the appropriate project-brain and sprint documents.
- **Plan:** produce exact `PLAN.md` revision with create/edit/delete paths, working directories, commands, dependencies, risk, side effects, rollback and tests. **Pause for real Gate I**; no product implementation yet.
- **Implement:** enter Develop **only after** verifying the human's approval for the exact current plan revision, approved files/commands and worktree. Do not broaden scope, silently use different commands, add dependencies, merge, publish or deploy. Record actual test/build results.
- **Refine:** diagnose read-only at any time. Apply fixes only if already covered by a still-valid Gate I; otherwise revise the plan and seek *new* Gate I in this same conversation.
- **Acceptance:** show evidence and concrete playtest instructions. Only the human's actual test/review supplies **Gate A**. A green CI run is not human acceptance.

When a person says “switch to Research,” “prepare PLAN,” or “switch to Develop,” **route to the appropriate safe procedure in the current thread**, without asking for a new chat or another skill. A capability switch is not a new approval. **“Switch to Develop” with no valid Gate I means stop source edits, show the current plan and ask for exact consent.**

“Stop” at Gate D/I/A means **pause the unsafe action and wait for a human reply in this same conversation**, not “close the thread.” After their reply, validate the actual record and current source state before proceeding.

## Three non-substitutable human gates

- **Gate D** — consequential game-design direction selected by a human; does not authorize source changes.
- **Gate I** — the human approved the **exact current `PLAN.md` revision**, enumerated operations/commands/dependencies/risk and any separately permissioned side effects. Scope expansion or an altered worktree invalidates stale permission.
- **Gate A** — the human personally playtested/reviewed and gave a recorded outcome; agents cannot self-accept.

Tools, sandbox settings, a provider sign-in, cross-model handoff text, synthetic tests, inherited messages, and a general “continue” are **never independent gate evidence**. Special operations (secrets, spending, destructive commands, public deployment, pushing/merging protected branches, external contacts) require separate explicit consent.

## Model switches and remote devices

- **Same conversational context:** do not require a fresh session to change workflow capability. Verify relevant files and gates before high-impact actions.
- **Same visible T3 Code thread, different provider:** the next provider may start a separate internal session. Re-read the allowed project records, current plan/approval and actual Git worktree. Do not trust only T3-transferred chat.
- **Different chat, machine, branch, worktree or lost context:** reconcile via file-first resumption. If approval is ambiguous, pause at `awaiting_approval` or `paused`; never infer permission.
- A remote iPad/browser is a client; source files and commands run on the selected host/cloud workspace. Check the actual worktree before assuming VS Code and T3 Code point at identical code.

## Output on each significant transition

State the **verified lifecycle/sprint status**, chosen procedure, human gate evidence (or pending), exact authorized scope (or none), actual file/command/test evidence (or not verified), blockers, and **one next safe human action**.

If the distributing framework repository's [ROUTE controller](../../../../prompts/ROUTE.md) is available, follow its fuller detailed routing examples. **Do not assume the framework repository is installed in a game project**; this skill and its game's six core project-brain files must remain usable independently. The optional detailed prompt catalog is supplementary, not a different source of authority.

**No automatic background work, no hidden credentials, no forced model router.** The methodology is model-neutral; provider invocation is always an optional host integration.
