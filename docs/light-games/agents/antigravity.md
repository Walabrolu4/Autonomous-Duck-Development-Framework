# Google Antigravity Integration

Google's official Antigravity runtime is an **optional agent host** for ADDF Light Games. It can use the **same project-level ADDF skill** as Codex, which avoids maintaining two conflicting copies of the methodology. Nothing in this framework requires a Google account, a paid Gemini plan, or Antigravity for ordinary design/planning work.

## When to use

Use Antigravity when you want Gemini-capable coding assistance inside Google's supported app, CLI, IDE or ACP interfaces, with the game's existing Markdown project brain and the same Gates D, I and A.

## Setup with a shared skill

1. Prepare the game repository's [six persistent project files](../reference/file-reference.md). Read `SECURITY.md` first.
2. Copy the [canonical skill](../../../integrations/shared/skills/addf-light-games/SKILL.md) into **your game** as `.agents/skills/addf-light-games/SKILL.md`.
3. Start the **official unmodified** Antigravity runtime in the intended game directory. Use its supported personal or organizational Google sign-in route.
4. Check whether the skill is actually discovered; a file in the ADDF framework repository alone is **not** an installed skill in your game.
5. Ask Antigravity to recover the last verified `STATE.md` and active sprint without touching game implementation code until a real, current Gate I exists.

The equivalent Codex install path is **the same** `.agents/skills/addf-light-games/SKILL.md`.

## Subscription and safety boundary

Google permits supported use of its **unmodified Antigravity harness**, including ACP integrations, while restricting direct consumer OAuth reuse or turning that harness into a raw model-proxy backend. A consumer Google AI plan is **not** an arbitrary third-party Gemini API credential. Do not extract login tokens, modify/bypass Antigravity, pool personal subscriptions or install unofficial credential bridges.

Check the official requirements and current terms before setup:
- https://antigravity.google/docs/skills
- https://antigravity.google/docs/faq
- https://antigravity.google/terms

This reference describes an intended integration; it does **not** establish that a particular account is eligible for every model, that subscription limits are unlimited, or that a real local login was tested.

## Model changes and handoffs

When transitioning from Codex to Antigravity in a supported client, keep the **same visible conversation** if the host allows it. Antigravity may still start a new internal model context. Before any source modifications, reconcile the actual game files, plan revision, human approvals, current worktree and pending test outcomes. Prior model text is helpful context but cannot authorize implementation by itself.

See the [handoff procedure](handoff.md) and [T3 Code integration](t3-code.md). If the host cannot retain the thread, fall back to a new chat with file-first resumption.

## Example: safe behavior

The game has `SPRINT.md` r1 with a human-approved high-contrast hazard style, but `PLAN.md` r2 has **not** received Gate I. Antigravity correctly lists the proposed file changes and asks the human to authorize r2; it must not use old r1 consent just because another provider's chat stated it was approved.

## Common failures

**Skill not discovered:** Verify exact game-root location, `SKILL.md` frontmatter, the installed runtime version and documented skill reload/discovery behavior.

**T3 Code shows a different game:** Check its active environment, branch and worktree. A thread can have portable conversation context while pointing to a separate checkout.

**Agent claims Google login provides general model API:** Do not substitute extracted consumer credentials for an authorized API; use the official runtime or separately approved API billing.

## Related

[Detailed Antigravity setup](../../../integrations/antigravity/README.md) · [Shared Skill](../../../integrations/shared/skills/addf-light-games/SKILL.md) · [Codex](codex.md) · [Cross-Provider Tests](../quality/cross-provider-testing.md)
