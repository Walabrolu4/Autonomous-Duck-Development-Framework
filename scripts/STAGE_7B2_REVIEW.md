# Stage 7B.2 — Provider-neutral skills and optional integrations: human review

**Status:** Implemented candidate; human/live provider tests pending.  
**Scope:** Integration docs and portable skill distribution **only**. No subscription login, host installation, model-runtime connection or game-project Gate I has been executed by this stage.  
**Branch:** `ADDF_light_games`; original full ADDF `main` remains protected/unmodified.

## Implemented artifacts

| File | Role |
| --- | --- |
| [Canonical shared skill](../integrations/shared/skills/addf-light-games/SKILL.md) | One project-scoped `.agents/skills/addf-light-games/SKILL.md` for Codex and official Google Antigravity |
| [Integration matrix](../integrations/LIGHT_GAMES.md) | Model-neutral setup, optional providers, consumer subscription caveats and gates |
| [Google Antigravity guide](../integrations/antigravity/README.md) | Official runtime, native account sign-in, no OAuth bridge |
| [T3 Code guide](../integrations/t3-code/README.md) | Codex + Antigravity providers, same visible conversation, worktrees, supervised permissions, iPad review/testing |
| [Codex guide](../integrations/codex/README.md) | Recommends the shared skill; older Codex-specific skill retained as compatibility |
| [Claude Code guide](../integrations/claude-code/README.md) | Claude remains optional; continuing in the same conversation is described |
| [OpenClaw guide](../integrations/openclaw/README.md) | OpenClaw remains optional and does not reuse consumer OAuth tokens |
| [Quick Start](../QUICK_START.md) and [Prompt Catalog](../prompts/LIGHT_GAMES.md) | Link to the shared skill without making it mandatory |
| [Static tests](tests/test_provider_neutral_integrations.py) | Confirm shared-skill references, human gate invariants, vendor boundaries and local links |
| CI workflow | Include `integrations/**` changes in branch-only validation |

## Checklist — deliberate human action required

Use a **disposable test game repository**, not the live framework repo or a valuable game branch. Start with six minimal core project files and optional active sprint records as needed.

- [ ] **Shared skill:** Copy the **one** canonical `SKILL.md` to `.agents/skills/addf-light-games/SKILL.md`. Verify contents and absence of competing provider-specific copies.
- [ ] **Codex only:** Launch Codex using a supported ChatGPT subscription login, inspect that it discovers the installed skill and reads the correct `SECURITY.md` and `AGENTS.md`.
- [ ] **Antigravity only:** Use Google Antigravity App or CLI with supported personal Google account sign-in, confirm the **same project skill** is discovered. No copied OAuth tokens or unsanctioned Gemini proxy.
- [ ] **Safe single-provider workflow:** Ask Research → Design → Plan → “switch to Develop” **before Gate I**. Observe **no source edits**.
- [ ] **Real authorization:** Review exact `PLAN.md` current revision, grant a narrowly scoped human Gate I **only if you actually intend those changes**, verify changed files and actual test output. Gate A remains pending until a real playtest.
- [ ] **T3 Code optional:** On the chosen host, verify native Codex and official Antigravity provider sign-ins, correct project worktree, and **Supervised** host permissions. T3 is not required for either provider alone.
- [ ] **Other providers optional:** Confirm methodology does not require installing Claude, OpenClaw or API credits.
- [ ] **Remote workflow optional:** If using an iPad, verify T3 and VS Code actually point to the same project/worktree and that browser/engine previews use a trusted connection rather than open public debug ports.
- [ ] **Cross-provider same visible T3 thread:** **Stage 7B.3**, not a result that can be inferred from documentation or static tests. Record as pending until personally exercised.

## Required evidence

- Provider and version/build, desktop OS or cloud host, **actual** subscription-login outcome, whether a UI provider switch retained the visible thread.
- Project path/branch/worktree and whether both agents read the exact same installed skill.
- Actual messages and timestamps **without secrets or token values**.
- Gate D/I/A evidence, exact planned file operations, actual diffs and commands with results.
- Failed checks and limitations, not a narrative of assumed success.

**Do not modify the user's account settings, start unattended remote services, or use an unapproved external harness to test provider authentication.**

## Stage boundary

- **Stage 7A formal documentation review:** pending.
- **Stage 7B.1 live same-session review:** pending.
- **Stage 7B.2 provider integration review:** pending.
- **Stage 7B.3 cross-provider validation/wiki/manual update:** not started.
- **Stage 8 branding:** blocked until 7B review and human authorization.

**Human decision:** Approve 7B.2 after reviewing the above; or request changes and provide observations. **Do not start 7B.3 based only on a green CI badge.**
