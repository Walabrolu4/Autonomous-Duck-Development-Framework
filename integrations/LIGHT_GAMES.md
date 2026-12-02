# ADDF Light Games — Model-agnostic Agent Integrations

**Stage 7B.2 implemented candidate · live provider validation and human review pending.**

ADDF Light Games is a **Markdown-based game-development workflow**, not an AI model subscription or mandatory orchestrator. Its authority lives in the game's `SECURITY.md`, `AGENTS.md`, `STATE.md`, real `DECISIONS.md`, and active `SPRINT.md` / `PLAN.md` / `REVIEW.md`. The [ROUTE controller](../prompts/ROUTE.md) describes continuous-session operation, with the same human **Gate D, Gate I, Gate A** regardless of model or UI.

## The default: one shared skill for Codex and Antigravity

**Canonical installable skill:** [`shared/skills/addf-light-games/SKILL.md`](shared/skills/addf-light-games/SKILL.md).

Copy this **one file** to the *game* repository at `.agents/skills/addf-light-games/SKILL.md`. Both Codex and Google's official Antigravity runtimes support project-scoped skills in `.agents/skills/` (see their published docs below). You do **not** need a second provider-branded skill directory in the game, or to open a new chat merely to change Research/Design/Develop capability.

The game project's root `AGENTS.md` remains independently sufficient for safe operation even if the installed agent cannot discover optional skills.

## Provider choices

| Host/provider | Installation | Account approach | Status |
| --- | --- | --- | --- |
| [Codex](codex/README.md) | **Shared skill** at `.agents/skills/addf-light-games/SKILL.md` | Supported first-party ChatGPT/Codex login; check the plan/host | Documented; live local setup not verified here |
| [Google Antigravity](antigravity/README.md) | **Same shared skill** at the **same path** | Official unmodified Antigravity runtime + supported Google sign-in | Documented; live local setup not verified here |
| [T3 Code](t3-code/README.md) | Optional client for the shared skill and separate Codex/Antigravity provider sessions | Provider-native ChatGPT and Google sign-ins; no credential copying | Documented; same-thread switch not yet live tested |
| [Claude Code](claude-code/README.md) | Optional `.claude/skills/addf-light-games/SKILL.md` adapter | First-party Claude login when desired | Existing optional adapter; not required |
| [OpenClaw](openclaw/README.md) | Optional advanced coordinator skill + playbook | Provider-specific supported auth; **never reuse extracted Google consumer tokens** | Advanced optional, not default |
| No integration/manual chat | Six core project Markdown files and prompt catalog | No special provider/plugin/account required to **plan** | Supported method; execution depends on tooling |

**No automatically installed accounts, runtimes, background services, model routers, APIs, secrets, or remote machines.** The skill is **declarative**: installing it doesn't grant access to source files, commands, subscriptions, or tool permissions.

## Authorization and model handoffs

1. Always read `SECURITY.md` first; never open secret/private files excluded by it.
2. Before any source edits, verify the human's exact current `PLAN.md` Gate I and real Git branch/worktree. A model/provider switch cannot transfer or renew stale approval.
3. “Switch to Develop” **without valid Gate I** is a request to show the plan and wait, not permission to implement.
4. A T3 Code provider switch may keep the **visible** thread while starting a new **internal** agent session and transferring selected context. Re-read durable files and approval records regardless of chat carry-over.
5. Human playtesting and actual Gate A are separate from synthetic tests, compilation, or agent confidence.
6. External effects (deployment, credential handling, destructive commands, purchases, merges, network exposure) need separate explicit consent.

## Consumer-subscription boundaries

- T3 Code's [Codex documentation](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-codex.md) describes ChatGPT plan/CLI sign-in.
- Its [Antigravity documentation](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-antigravity.md) describes Google's official runtime and Google account sign-in.
- Google's [Antigravity FAQ](https://antigravity.google/docs/faq) permits supported use of the **unmodified official runtime** (including ACP), but prohibits extracted/reused subscription credentials outside the runtime, bypassing/altering it, and repurposing it as a raw model proxy. This framework **does not** provide such a proxy or promise limitless cross-provider delegation.
- A paid Google AI subscription isn't a direct Gemini model API key in an arbitrary third-party harness. If direct model API access is required, it is a **separate optional billing decision** outside the core workflow.
- Authentication availability, quotas, provider choices and host features can change. Verify the installed version and official terms before making account claims.

## Single-host and remote workflow

Prefer **one exact game repository/worktree** for all providers. If T3 Code has isolated worktrees, open that actual path in VS Code before reviewing diffs. If developing from an iPad, treat it as a client to an authorized development host; browser previews, secure tunnels and streamed native editors have different testing limitations. See [Remote Development and Access](../docs/light-games/reference/remote-development.md).

## Installation and test integrity

1. New game: install only the six minimal project files. Existing game: read-only audit and explicit reviewed adoption.
2. Copy the canonical skill **once**; do not silently overwrite an existing `.agents/skills/addf-light-games/` or `AGENTS.md`.
3. Verify actual skill discovery in the chosen provider and correct project root.
4. Check that Research → Design → Plan happens within one conversation with no unauthorized game-source writes.
5. With Gate I missing, request Develop: no writes. After **deliberate** approval of a specific plan, check only listed operations execute; then ask the human to playtest for Gate A.
6. Verify reverse provider handoff only when available and record real user-observed evidence. An automated text/prompt check is **not** a live provider test.

**Stage status:** [7B.2 review checklist](../scripts/STAGE_7B2_REVIEW.md) is pending human verification. Stage 7B.1's live review also remains pending. Do not begin 7B.3 or Stage 8 Branding merely because these files exist.

## Vendor references

- Codex skills: https://learn.chatgpt.com/docs/customization/overview
- Google Antigravity skills: https://antigravity.google/docs/skills
- Google Antigravity terms and FAQ: https://antigravity.google/docs/faq
- Claude Code skills: https://code.claude.com/docs/en/skills
- T3 Code supported providers: https://github.com/pingdotgg/t3code/blob/main/docs/user/install.md
- T3 Code portable handoffs: https://github.com/pingdotgg/t3code/blob/main/docs/user/portable-handoffs.md
