# T3 Code: One Conversation, Multiple Provider Agents

T3 Code is an **optional interactive client** for controlling coding agents such as Codex and Google's official Antigravity runtime. It may preserve the **same visible conversation** while handing work between providers. ADDF Light Games does **not** depend on T3 Code, nor does the UI grant game-source permissions or human approval.

## When to use

Use this guide when you want to alternate Codex and Antigravity, keep one user-facing conversation, inspect agent changes from another device, or diagnose a T3 Code worktree/context mismatch.

## Prerequisites

- A game folder using the six ADDF Light project files, with `SECURITY.md` and `AGENTS.md` read first.
- The [one shared skill](../../../integrations/shared/skills/addf-light-games/SKILL.md), optionally copied into **the game** at `.agents/skills/addf-light-games/SKILL.md`.
- Your chosen provider runtimes **independently** authenticated via their **supported first-party** login methods. Never paste consumer tokens into files or a custom auth proxy.
- A trusted development host and project Git checkout. If you use T3 remote/mobile access, see [Remote Development](../reference/remote-development.md).

Installation steps: [T3 Code integration guide](../../../integrations/t3-code/README.md).

## During one visible T3 Code thread

1. Start a thread in the *correct project and worktree*. Ask the agent to read the safe project brain and report active sprint, approvals and next safe action.
2. Research, decide, design and prepare an **exact** `PLAN.md` revision in that thread. The agent must stop source edits until real Gate I.
3. Switch the **provider/model** using the installed host's supported picker **after the current turn settles**. Do not confuse a provider picker with an ADDF workflow mode selector.
4. On the first turn after the switch, require the receiving model to **verify `SECURITY.md`, `STATE.md`, active `SPRINT.md`/`PLAN.md`/`REVIEW.md`, the actual branch/worktree and genuine consent evidence** before changes.
5. Ask the receiving provider to summarize the authorized scope (or say **not authorized**) and **one next safe step**. With Gate I missing or stale, it must not write source.
6. If the reviewed plan is genuinely approved, the receiving provider can implement only its listed files/commands. Record actual test results. The **human** still performs Gate A.

T3 Code documents **portable conversation context**, not a promise that both providers share an identical internal native session. Its actual behavior can vary by version, provider and checkout setup.

Official documentation:
- https://github.com/pingdotgg/t3code/blob/main/docs/user/portable-handoffs.md
- https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-codex.md
- https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-antigravity.md
- https://github.com/pingdotgg/t3code/blob/main/docs/user/thread-sidebar.md

## Common worktree trap

A T3 Code thread may run in an isolated Git worktree. VS Code, or the other provider, could be editing a **different directory with the same repo name**. Verify the actual working root, branch, current commit and uncommitted changes for both providers. Never force-copy or reset source just to make the two screens appear synchronized.

The receiving agent should also avoid replaying incomplete or unknown-outcome commands blindly after the handoff.

## iPad: code, run, and playtest

Run T3 Code on an authenticated remote host and connect from your iPad client; open the same worktree in VS Code Remote Tunnels for Git review and terminal access. Use only approved build/test commands, private browser previews and (for Unity/Unreal) separately configured remote desktop/streaming. A green automated test does not substitute for the **human's actual Safari/gameplay observations** at Gate A.

For details, see [Remote Development & Access](../reference/remote-development.md) and [Testing](../quality/testing.md).

## Example

Codex authors `PLAN.md` r1 for a hazard outline. You switch to Antigravity **inside the visible T3 thread** before giving Gate I. Antigravity must identify Gate I as **pending** and decline to edit the game. After you explicitly authorize r1, Antigravity may implement exactly the approved scope, run listed tests, and leave Gate A for your real playtest. Switch back to Codex; it must reconcile the changed files and recorded evidence before continuing.

## Failure modes

**New visible thread required:** Your T3 build/provider may lack the desired switching behavior. Use file-first [RESUME](../../../prompts/RESUME.md) in another chat and record that same-thread testing was **not achieved**.

**Conversation history says approved:** The plan revision, actual human response and current files still govern.

**Model changed but code looks stale:** Check worktrees and active branch, not only the provider picker.

## Related

[Continuous Session](../guides/continuous-session.md) · [Codex](codex.md) · [Antigravity](antigravity.md) · [Handoff](handoff.md) · [Cross-Provider Tests](../quality/cross-provider-testing.md)
