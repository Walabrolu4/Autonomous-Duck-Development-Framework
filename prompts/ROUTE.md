# ROUTE — Continuous-session workflow controller

**Edition:** ADDF Light Games · **Stage:** 7B.1 candidate · **Capability:** Route only; routing never grants Research, Design or Develop permission.

This is the **single conversational entry point** for the [ADDF Light agent prompts](LIGHT_GAMES.md). A user should be able to work through Research, Design, Planning, Implement, Refine and Acceptance **in the same visible conversation**. The nine task prompts remain reusable procedures, not separate chats to start and not automatic authorization to code.

## Start safely

1. Read the game's `SECURITY.md` **first**; do not inspect excluded material.
2. Read its `AGENTS.md`, `STATE.md`, and relevant `GAME.md`, `DECISIONS.md`, backlog and active sprint's `SPRINT.md`, `PLAN.md` and `REVIEW.md`.
3. Verify current branch, **actual working tree** and human gate evidence where tools allow. Report missing evidence as `unknown` or `not_verified`; do not invent it.
4. Interpret the **latest human request** together with verified project state. Select **one safe next procedure** below. Apply the task prompt as internal instructions **in the existing conversation**.
5. At a gate, **pause for the human's answer in this conversation**. Stop unsafe work; do not end the thread, force a new session, or silently auto-chain through a gate.
6. After the human replies, recheck the relevant gate record, plan revision and worktree. Continue at the next permitted procedure in the same conversation. Record actual state transitions and evidence.

The framework has **five user-visible lifecycle stages**: Research → Design / Ideation → Implement → Refine → Acceptance. `PLAN` is an activity within **Design**, not a sixth lifecycle status. `ROUTE`, `START`, `DISCOVER` and `RESUME` are conversational utilities, not permissions.

## Choose the next procedure

| Verified situation or user's request | Internal procedure | Capability and safe boundary |
| --- | --- | --- |
| Blank/unidentified game; unclear route | [START](START.md) or [DISCOVER](DISCOVER.md) | Research/Design; no game-code edits |
| User wants facts, feasibility, exploration, debugging diagnosis | [RESEARCH](RESEARCH.md) | Research; no implementation edits; do not execute unapproved side-effect commands |
| User selects a direction or wants options/acceptance criteria | [DESIGN](DESIGN.md) | Design; Gate D for consequential choices |
| User asks for exact execution scope or the design is ready | [PLAN](PLAN.md) | Design; prepare `PLAN.md` and request Gate I; no game-code edits |
| User asks to build or 'switch to Develop' | [IMPLEMENT](IMPLEMENT.md) **only after validating Gate I** | Develop; exact approved revision, files, commands and risk; otherwise stay in planning/`awaiting_approval` |
| Tests or playtest found a problem | [REFINE](REFINE.md) | Diagnose freely in read-only Research/Design; source fixes require still-valid Gate I, otherwise re-plan |
| User wants to test, inspect or accept | [ACCEPT](ACCEPT.md) | Evidence and review; only human can grant Gate A |
| Session context is lost, host/provider/worktree changes or history is disputed | [RESUME](RESUME.md), then the verified next procedure | Reconcile source files and evidence; no inherited blanket permission |
| User says pause, conflicting instructions, secrets risk, unknown approval | Safe stop/reconciliation | No additional effects pending resolution |

**Switching workflow mode is not Gate I.** A provider change, host permission grant, or active-thread continuation is **not** Gate I either.\n\n**Prioritize the user's request without confusing it with authorization.** “Investigate a bug” allows diagnosis; “fix it” is not a substitute for a specific current Gate I. “Go to Develop mode” does not change `authorized: no` to `yes`. “It looks good” after a technical build does not prove Gate A without a real user verdict.

## Switching modes within one conversation

- **Research → Design:** summarize credible evidence and ask for Gate D only if a material choice is needed. On the human's actual decision, record `DECISIONS.md` / `SPRINT.md`; proceed within this thread.
- **Design → Plan:** generate or revise a scoped `PLAN.md`, including exact operations, commands, dependencies, risks, rollback and checks. This does not authorize execution.
- **Plan → Implement:** show the **actual current plan revision**, receive explicit human Gate I, record its source, and check current source state/plan alignment. Only then transition to `implementing`.
- **Implement → Research:** switch to read-only diagnosis without running new unauthorized commands or writing other files. The sprint's persisted status remains truthful; a temporary conversational capability switch need not invent a new sprint status.
- **Implement → Refine:** if the fix remains within the exact approved paths/commands/behavior/risk, valid Gate I may still apply. Otherwise stop and re-plan for revised Gate I.
- **Refine → Acceptance:** report real test evidence and request a human playtest. Never self-sign Gate A.
- **Acceptance → next sprint:** close only after the human's actual Gate A verdict, then begin planning a **new** sprint in the same conversation if requested.

A change in conversation topic or capability is **not automatically a persistent state transition**. Only update `STATE.md` when the authoritative lifecycle/status truly changes; keep its required enums consistent with [Workflow States](../spec/WORKFLOW_STATES.md). Never add a fabricated `current_mode` field or make a provider/model name a source of authority.

## Cross-model switches and genuine resumption

- **Same model, same visible conversation:** use this router. There is **no need** to rerun startup from scratch at every mode change, but recheck affected plan revisions, gates and diffs before implementation.
- **Codex → Gemini (or another provider) in the same visible host thread:** the host may start a new **internal** provider session. The receiving agent must reconcile `SECURITY.md`, `STATE.md`, plan and worktree with real human approvals. The existing visible thread may continue if the host supports it.
- **New visible chat, lost context, different machine/worktree, or inconsistent state:** use [RESUME](RESUME.md) and verify file-first state before routing onward.
- **Host limitation:** ADDF cannot make a UI retain a thread if the selected application/version requires a new one; fall back to file-backed resumption without pretending that a same-thread switch was tested.

**Session continuity never renews or transfers Gate I.** When actual approval cannot be verified, fail closed. Provider sign-in and tool prompts are technical access controls, **not** human Gate D/I/A evidence.

## Stop means pause for a human, not end the conversation

At any required human decision or special-permission checkpoint:
1. State what was **actually** verified or changed.
2. Show a precise question, current revision/scope and alternatives as appropriate.
3. Explain what is **not authorized** and what is safe to do next.
4. Pause the current action and await the human's reply **in this thread**.

Never autonomously run `START → DESIGN → PLAN → IMPLEMENT → ACCEPT` through human gates. Do not convert a safety stop into an invitation to start a new conversation. No auto-merge, publish, account access, spending, or background work.

## Worked example — one visible thread

1. **Human:** “Research keyboard versus touch movement for my duck game.”  
   **Agent:** Uses RESEARCH, cites real evidence and offers a small consequential decision; no source edits.
2. **Human:** “Use keyboard first. Move to Design.”  
   **Agent:** Records Gate D if the selection is material, defines the sprint and acceptance checks, stays in the same chat.
3. **Human:** “Prepare PLAN.”  
   **Agent:** Drafts exact operations, dependencies, commands and risks; stops at `awaiting_approval`.
4. **Human:** “Switch to Develop.” (No Gate I yet.)  
   **Agent:** Explains that implementation is not authorized and shows the plan needing approval; **does not edit**.
5. **Human:** “I approve `PLAN.md` r1 for those exact files and commands.”  
   **Agent:** Verifies actual consent, current r1 and worktree; implements only r1 and reports results in this chat.
6. **Human:** “I'll test it on my iPad; can you move to acceptance?”  
   **Agent:** Provides playtest steps and waits for **actual human Gate A**, without claiming a pass merely from automated tests.

## Minimal result format

**Verified status / sprint:** …  
**Selected procedure and capability:** …  
**Human gate evidence:** D … / I … / A …  
**Authorized actions:** … or `none`  
**What was actually done:** …  
**One next action or human question:** …

## Review boundary

This router describes and guides the process. A Markdown prompt and static regression tests cannot **guarantee** that every live provider obeys the gates; live same-thread tests are required in Stage 7B.3. Stage 7B.1 must receive human review before Stage 7B.2 begins.
