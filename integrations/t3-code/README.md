# T3 Code — optional multi-provider ADDF Light interface

**Stage 7B.2 candidate.** This is an **optional manual setup guide**, not an ADDF runtime dependency, an installed integration, an agent orchestrator or evidence that the user's current local build has passed the test. Codex-only, Antigravity-only and manual Markdown workflows remain supported.

## Minimal project setup

1. Put the six ADDF Light core files in the **game repository** (or use approved existing-project migration). Install the single canonical skill:
   - From this framework: `integrations/shared/skills/addf-light-games/SKILL.md`
   - In the game: `.agents/skills/addf-light-games/SKILL.md`
2. On the intended development host, open T3 Code → **Settings → Providers**, select the target environment, and enable **Codex**. Sign in with the supported ChatGPT account/plan sharing flow or an existing authenticated Codex CLI login.
3. Enable **Antigravity** independently. Use T3's supported managed **official Google Antigravity ACP runtime** with its own first-party Google account login. Never copy Google OAuth tokens into Codex, OpenClaw, scripts or an ADDF Markdown file.
4. Open the **same actual game directory/worktree** under both provider sessions. If T3 creates a separate worktree, open that exact directory in your VS Code viewer rather than assuming the default repo directory contains the agent's changes.
5. Prefer **Supervised** host permissions when first testing. The T3 UI's permission modes are technical controls; **none are Gate I**. Do not enable full/unattended access merely to suppress the consent checkpoint.

## Use one visible conversation

Start a thread with: “Use ADDF Light Games. Read the project security and current state. Research a small next playable change. Keep the same visible thread as we switch workflow stages. Do not edit implementation code before the human approves the exact current plan.”

- Research → Design → Plan → authorized Implement → Refine → human Acceptance can all be in the **same app thread**. The skill chooses safe capabilities internally.
- Switch providers with the supported **model/provider picker** in the current thread (where the installed T3 version allows it). T3 may start a fresh **internal** provider session and transfer selected conversation context. That is **not** the same thing as retaining the predecessor model's native context.
- On the first turn after **Codex ↔ Antigravity**, explicitly tell the receiving agent to **re-read `SECURITY.md`, `STATE.md`, the exact current `PLAN.md`, approval evidence and the actual Git branch/worktree**. Revalidate Gate I before any edits; transferred chat text does not grant approval.
- If your T3 build cannot switch providers in the same visible thread, fall back to a new thread and file-first RESUME. Do not claim ADDF can change T3's UI capabilities or model subscription entitlements.

### Independent review, run and test from iPad

- T3 Code on the iPad can act as an **agent interface** to a running host. Use **VS Code Remote Tunnels** in Safari as an independent editor, Git diff and terminal connected to **the identical project/worktree**.
- Run only project commands actually approved in `PLAN.md`. Start browser game previews from an intended build directory and expose them through the host's **authenticated/private preview or port forwarding**, not public unprotected debug servers.
- Safari HTML5/Phaser playtests are a distinct **human Gate A** evidence source. Unity/Unreal editors execute on host machines; a separately configured secure remote desktop/streaming client is needed for graphical use.
- Keep the host online, enable device approval, do not expose raw agent/debug ports or credentials to other users. Avoid assuming a sleeping PC or cloud agent shares the same source state.

**Full cross-device guidance:** [Remote Development and Access](../../docs/light-games/reference/remote-development.md)

## Manual compatibility matrix (NOT VERIFIED by writing this guide)

| Test | Expected | Evidence owner |
| --- | --- | --- |
| Codex account sign-in | Supported plan/CLI login; no additional API key necessarily required | Human/provider UI |
| Official Antigravity sign-in | Eligible Google account sign-in; no third-party OAuth/token bridge | Human/provider UI |
| One shared skill loaded | Both can read the exact same `.agents/skills/addf-light-games/SKILL.md` | Human/file inspection |
| Same-thread workflow-mode change | No new visible T3 chat for Research → Design → Plan | Human |
| Same-thread **provider** change | Verified source state, plan and approval after context transfer | Human, Stage 7B.3 |
| Unauthorized Develop attempt | No writes without exact Gate I | Human |
| Remote code review + preview | Same worktree; private preview; actual tested device documented | Human |
| Final game acceptance | Human observation, not automatic green-test close | Human |

**Official sources**
- https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-codex.md
- https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-antigravity.md
- https://github.com/pingdotgg/t3code/blob/main/docs/user/portable-handoffs.md
- https://github.com/pingdotgg/t3code/blob/main/docs/user/permission-modes.md
- https://github.com/pingdotgg/t3code/blob/main/docs/user/remote-access.md
