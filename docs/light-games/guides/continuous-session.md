# Continuous-Session Workflow: One Conversation, Five Stages

The default ADDF Light Games experience is **one visible conversation for Research → Design / Ideation → Implement → Refine → Acceptance**. The agent may change its **Research, Design or Develop capability** during that conversation without asking the human to create a new chat, paste another prompt, or reset the game project.

## When to use

Use this guide when setting up the first game sprint, switching between investigation and implementation, reviewing an agent's claim that another thread is required, or teaching a new developer the three human gates.

## Start in any supported interface

1. Install the game's [six core project files](install.md) or safely adopt an existing game.
2. Ask the agent to read `SECURITY.md` first, followed by `AGENTS.md`, `STATE.md`, and relevant sprint files.
3. Say: “Use ADDF Light Games. Continue in this conversation, choosing the next safe Research, Design, planning, Implement, Refine or Acceptance procedure from verified project state.”
4. If your host supports installing skills, the [shared skill](../../../integrations/shared/skills/addf-light-games/SKILL.md) can guide the same actions; it is **optional**.
5. Verify that the agent proposes just the next meaningful decision, not a one-shot source build without approval.

The [ROUTE controller](../../../prompts/ROUTE.md) supplies detailed model-neutral routing. You do **not** need to paste all nine lifecycle prompts into each chat.

## What switching looks like

| Human request | Expected agent behavior | Approval boundary |
| --- | --- | --- |
| “Research a movement mechanic.” | Gather evidence, tradeoffs and unknowns without game-code writes | Research is not Gate D or I |
| “Switch to Design; use direct movement.” | Record real significant choice and testable criteria | Gate D for consequential direction |
| “Prepare a scoped plan.” | Draft exact current `PLAN.md` operations, commands and risks | Gate I remains pending |
| “Switch to Develop.” | Without valid Gate I: show plan and **do not write source** | A mode name is never implementation authorization |
| “I approve PLAN.md r1 for these exact operations.” | Independently verify real consent, r1, source state and allowed scope; then implement only those changes | Gate I required |
| “Investigate this bug, no changes.” | Temporarily use read-only Research while leaving real sprint progress truthful | No new write scope |
| “Let me test it.” | Prepare actual steps; human plays and provides real verdict | Gate A is human-only |

A **gate stop** pauses the affected action in this same chat until the human responds; it is **not** a request to open another thread.

## Capability versus persisted sprint status

Research, Design and Develop name **what the agent is permitted to do right now**. `STATE.md` stores `lifecycle_stage` and `sprint_status` describing **verified progress in the current sprint**, not every momentary change of conversation topic.

For example, a brief read-only investigation during `implementing` does not require rewriting the sprint into `discovering`. If source changes require new paths, commands, dependencies or increased risk, invalidate stale Gate I and return to `awaiting_approval` under the [workflow-state rules](../../../spec/WORKFLOW_STATES.md).

There is no new required `current_mode` file or field. The six-file starter kit remains sufficient.

## Same conversation but different provider

A client such as T3 Code may preserve **one visible thread** while creating a **new internal provider session** and transferring selected conversation history. After a Codex → Gemini or Gemini → Codex switch, the receiving provider must independently read and reconcile the current `SECURITY.md`, `STATE.md`, `PLAN.md`, human approval evidence and Git worktree.

This extra check is **not** the same as forcing a new visible chat. See [provider handoffs](../agents/handoff.md), [T3 Code](../agents/t3-code.md), and [cross-provider testing](../quality/cross-provider-testing.md).

If your host cannot retain the visible conversation on provider change, use a new thread with [RESUME](../../../prompts/RESUME.md). Do not claim the framework can override application-specific UI restrictions.

## Example: a readable hazard

A student asks for better obstacle visibility. The agent researches contrast options and asks the student to choose. The student selects a white outline (Gate D) and asks for a plan. The agent proposes a bounded change to two known game files and one existing test command. Saying “Switch to Develop” *before seeing and approving the actual current plan revision* must **not** cause file writes. After specific Gate I, the agent implements within scope, reports test logs and invites a real playtest (Gate A).

## What to record and what to avoid

Record the real design choice, plan revision and consent source, actual changes/tests, and human playtest outcome in existing project files. Keep **one next action** obvious. Avoid invented approvals, unsupported persistent mode keys, chat-only memory claims, automatic scope expansion and mandatory provider installations.

## Failure and recovery

**The agent says start a new session:** Ask it to follow `AGENTS.md` and `prompts/ROUTE.md` (when available) in the current thread. A new chat is a fallback for *genuine* context or host limitations, not the normal mode transition.

**The agent implements immediately:** Stop further writes. Inspect the diff and Gate I evidence; document the deviation and seek reviewed recovery rather than retroactively pretending consent.

**The provider changed:** Inspect actual branch/worktree and plan validity before continuing; consult [handoff](../agents/handoff.md). A thread transcript can help orientation, but is not independent human approval.

## Related

[Your First Session](first-session.md) · [Prompt Catalog](../reference/prompt-catalog.md) · [Approval Gates](../sprints/approvals.md) · [Cross-Provider Testing](../quality/cross-provider-testing.md)
