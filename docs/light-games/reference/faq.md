# Frequently Asked Questions

## Can I switch workflow modes without opening a new conversation?

Yes. Research, Design, planning, approved Develop, Refine and human Acceptance can run in the **same visible conversation**. A stop at Gate D/I/A means await human input, not close the chat. Changing mode does not grant Gate I. See [Continuous Session](../guides/continuous-session.md).

## Can Codex and Google Antigravity use the same ADDF skill?

The documented project-level approach is **one canonical shared skill** under `.agents/skills/addf-light-games/SKILL.md`, with each provider using its own supported first-party authentication. See [Codex](../agents/codex.md), [Google Antigravity](../agents/antigravity.md) and [T3 Code](../agents/t3-code.md). The human must verify real installation and provider behavior; documentation does not mean a live sign-in succeeded.

## Does T3 Code guarantee a Codex → Gemini handoff in the same native model session?

No. T3 can transfer conversation context and preserve a **visible** thread where supported; different providers may use different **internal** sessions. The receiving agent still rereads project files, plan and actual human approvals and checks the worktree. A real same-thread pass requires [live testing](../quality/cross-provider-testing.md).

## Do I need an AI coding agent to start?

No. Plain chat and Markdown are enough for ideation, research, planning and producing proposed file edits. A coding agent becomes useful **after Gate I**, when a particular set of implementation operations has been authorized.

## Do I need to know programming?

Not to begin. Light can support learning through relevant tradeoffs and small experiments. A person still needs to evaluate the game's actual behavior and make material design choices.

## Can I start without an idea?

Yes. The agent should offer two or three mechanically distinct options and ask one meaningful question at a time. “I don't know yet” is a valid response.

## Does Light mean weaker safety than original ADDF?

No. It reduces daily file/navigation burden but preserves role boundaries, a dry run, exact implementation authorization, file-backed memory and human acceptance. See the [comparison table](../foundations/comparison.md).

## Is ADDF Light Games a game engine?

No. It can guide a web Canvas/Phaser game, Godot or Unity project, or another playable system. It doesn't automatically install any of them.

## Why six project files and three sprint files?

The six persistent files hold safety, rules, game intent, current status, decisions and backlog. Once a sprint exists, three files separate the **what** (`SPRINT.md`), **how/authorization** (`PLAN.md`) and **results/acceptance** (`REVIEW.md`).

## Why not ask AI to generate my entire game?

Large one-shot outputs hide assumptions and make playtesting difficult. Bounded slices expose the important mechanic early and let a human learn from actual feedback.

## Can the agent make any decisions?

Yes, routine reversible T0 implementation details inside approved scope. It cannot choose significant mechanics, architecture, cost/privacy risks or player acceptance without human authority.

## Is a green GitHub Actions check proof that a game is ready?

No. It can establish specific tested behavior or structural consistency. It cannot prove the player's experience or that a human actually approved the current plan.

## Can the validator verify that I approved something?

It can check whether an approval *record* has consistent fields and a matching revision. It cannot authenticate the actual human or reconstruct the exact historical plan snapshot from Markdown alone. Treat warnings seriously.

## Can I use my existing project?

Yes, through a **read-only audit and reviewed migration**. Don't overwrite existing `AGENTS.md`, source files or GDD. Preserve original ADDF history if the project already uses it.

## What about Claude Code, Codex and OpenClaw?

The methodology remains provider-neutral. Codex and Google Antigravity can use the [same shared project skill](../../../integrations/shared/skills/addf-light-games/SKILL.md); T3 Code is an optional multi-provider interface. Claude Code and OpenClaw remain optional, not required for subscription-first development. **Live host installation and provider-switch tests are not certified by documentation or CI alone.** OpenClaw's coordinator does not provision remote access or background jobs simply because its skill exists.

## Must I use GitHub?

No. Local files are the minimum. Git is helpful for revisions, diffs and provenance, but the methodology is not tied to a specific hosting site.

## What if I reject a sprint?

Preserve the rejection and observations in `REVIEW.md`. The agent proposes refinement or abandonment, seeking fresh Gate D/I as needed. It cannot silently mark the sprint accepted.

## What if I change my mind mid-sprint?

Record the new significant choice, revise affected scope/criteria and invalidate stale technical approval. The agent should explain the smallest safe way forward.

## How is the complete manual maintained?

The wiki pages are canonical, listed in an ordered manifest. `scripts/build_light_manual.py` generates `MANUAL.md` with stable chapter anchors and rewrites internal links. CI checks that the committed manual matches generated content.

## Common failures

**Assuming the FAQ overrides exact contracts:** It doesn't. Follow the approved `spec/` files and current project evidence.

**Assuming a skill is installed because the repo contains it:** Verify actual host discovery.

## Related

[Getting started](../guides/first-session.md) · [Comparison](../foundations/comparison.md) · [Troubleshooting](troubleshooting.md)
