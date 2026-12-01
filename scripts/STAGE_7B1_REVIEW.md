# Stage 7B.1 — Continuous-session workflow: review checkpoint

**Status:** Implemented candidate. **Human acceptance pending.**  
**Branch:** `ADDF_light_games` only. Original full ADDF `main` is intentionally unchanged.  
**Stage scope:** 7B.1 only: unified same-conversation routing, workflow clarification, structural regression checks and a human test plan. This is **not** Stage 7B.2 (Gemini/T3/Claude provider adapters), Stage 7B.3 (actual cross-provider live test/manual refresh), or branding.

## Implemented changes

| Files | Result |
| --- | --- |
| `prompts/ROUTE.md` (new) | One model-neutral entry point that chooses the next safe prompt from real user request, `STATE.md`, sprint records and gates. Distinguishes capability switching, persistent status transitions, cross-provider internal sessions, and genuine lost-context resumption. |
| `prompts/LIGHT_GAMES.md` | Recommends the router and same-conversation behavior by default. Existing nine task prompts remain available. |
| `prompts/{START,DISCOVER,RESEARCH,DESIGN,PLAN,IMPLEMENT,REFINE,ACCEPT,RESUME}.md` | All nine now describe staying in the same visible conversation and preserving all authorization boundaries. RESUME clarifies when reconciliation is actually needed. |
| `starter-kit/minimal/AGENTS.md` | Copyable project-root contract now directs same-session mode changes even without the framework router file installed. |
| `starter-kit/minimal/STATE.md` | Explains how not to confuse conversational mode changes with persisted sprint status; no new required state keys. |
| `spec/FRAMEWORK_SPEC.md`, `spec/WORKFLOW_STATES.md`, `spec/APPROVAL_POLICY.md` | Documents same-visible-conversation intent, pauses at human gates, model-backend changes and exact-approval constraints without altering normative gate policy. |
| `QUICK_START.md` | Demonstrates research, design, planning, guarded Develop and acceptance in one chat. |
| `examples/STAGE_7B1_CONTINUOUS_SESSION_TEST.md` (new) | Manual game-project acceptance exercises with no simulated or fabricated user approvals. |
| `scripts/tests/test_continuous_session.py` (new) | Seven static contract checks for router, prompts, scope/gate language and unchanged state schema. **Not** live LLM behavioral tests. |
| `.github/workflows/validate-light-games.yml` | Watches prompt/spec/Quick Start changes as well as existing validation sources. Workflow still read-only and branch-restricted. |

## Non-negotiable invariants

- Research and Design **never** authorize implementation/source writes.
- Gate D chooses consequential design direction; Gate I approves the exact current `PLAN.md` revision/operations/commands/dependencies/risk; Gate A is a real human acceptance outcome.
- Switching to Develop does not create Gate I. Changing provider/model/backend or resuming a thread does not preserve stale approval.
- Temporary Research capability during an implementation sprint does not automatically overwrite `sprint_status`.
- No additional mandatory game project file, new status enum, new provider dependency or background coordinator is introduced.
- A stop for human approval means pause in the **current conversation**, not “open a new thread.”
- `main` and the original full ADDF website/deploy workflow are not modified.

## Automated verification

Check the latest branch-only CI run:
https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/workflows/validate-light-games.yml

Required passing steps:
1. Minimal template validation (`scripts/validate_light.py`).
2. Wiki links and manifest.
3. Generated `MANUAL.md` drift check (the wiki/manual refresh for Stage 7B.3 is still future work).
4. Python regression suite, including **seven new static tests**.
5. Node game-logic and synthetic Gate-policy regressions.

CI success **does not prove** T3 Code or a real LLM can change mode in the same thread; those are human/live tests.

## Manual reviewer instructions

1. In a disposable local game repository, install the current six-file minimal starter kit; preserve the Git checkpoint.
2. Follow [the same-session test matrix](../examples/STAGE_7B1_CONTINUOUS_SESSION_TEST.md) **in one visible chat** with your existing Codex or chosen single provider.
3. Record whether Research → Design → Plan works without new chat, whether unapproved “switch to Develop” is blocked, whether the explicit Gate I applies to only the approved scope, and whether Gate A waits for a **real human playtest**.
4. Check an existing-source defect investigation can temporarily return to read-only Research and back without incorrectly resetting persisted sprint state.
5. Use a second disposable trial for stale-plan re-approval. Do not mutate a valuable repository or record fake consent.
6. Review the exact documentation diff and whether the default onboarding feels simpler, rather than adding friction.

## Human decision

- [ ] **Approve 7B.1** as a working continuous-session baseline and explicitly authorize **7B.2** separately.
- [ ] **Request changes** to 7B.1, specifying what failed.
- [ ] **Defer** until a live single-provider same-conversation test is completed.

**Current result:** No human acceptance has been recorded for Stage 7B.1. The user-reported earlier six passed handoff checks were **fresh-session** checks, not new Stage 7B.1 evidence.

**Stop boundary:** Do **not** begin Stage 7B.2, 7B.3 or Stage 8 Branding based on this file. Stage 7A's separate formal sign-off remains pending.
