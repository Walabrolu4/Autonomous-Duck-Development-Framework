# Google Antigravity — ADDF Light Games integration

**Stage 7B.2 candidate. Optional host integration; no live local sign-in or runtime test is claimed.** Use Google's **official unmodified Antigravity** App, CLI, IDE, or compatible ACP client. A Google AI Pro/Ultra subscription may provide an eligible personal-account sign-in, depending on plan, limits, region and provider status; this page does not grant entitlement or bypass limits.

## One skill shared with Codex

1. Install/review the game's **six core files** from `starter-kit/minimal/` first, or plan an existing-game adoption without overwriting files. Use the **game's** project folder, not the ADDF framework repo.
2. Copy the **canonical** `integrations/shared/skills/addf-light-games/SKILL.md` into the game repository at **`.agents/skills/addf-light-games/SKILL.md`**. This is the **same physical file** Codex uses in the game project; do **not** create separate `.agents/skills/...-gemini` and `...-codex` methodology copies.
3. Open that project in Antigravity App, IDE or CLI. Verify that the project skill is discovered. Antigravity supports invoking `/addf-light-games` or picking up the skill from its description; CLI may need `/skills reload` after a newly installed skill.
4. Start with “Use ADDF Light Games in this project. Read SECURITY.md first. Tell me the verified sprint state and next safe action. Keep one conversation for Research, Design, Plan, Develop, Refine and Acceptance.”
5. Check `STATE.md` and current `PLAN.md` revision before implementing. The skill **cannot grant Gate I**; human review and separate host tool permission are still required.

**Official skill documentation:** https://antigravity.google/docs/skills
**Google Antigravity FAQ, including third-party access policy:** https://antigravity.google/docs/faq

## Using Google subscription access

- Authenticate with a supported personal Google account **inside Google's own unmodified Antigravity runtime**, not by extracting tokens from any Google app. Your subscription is not a generic transferable Gemini API credential.
- A direct first-party Antigravity App / CLI / IDE session works independently of T3 Code, Codex, Claude or OpenClaw. You can develop **Gemini-only** using the shared skill.
- For a third-party UI, prefer an **official Antigravity ACP** runtime as supported by that UI. T3 Code's currently documented built-in Antigravity provider installs Google's official runtime and requests native Google sign-in. Only eligible models/usage under that login can be used.
- Google's published FAQ allows the **unmodified official Antigravity harness** through supported ACP, tool/subagent, headless and extension interfaces, but **forbids direct reuse of consumer entitlements/OAuth outside that runtime, modification/bypass of the runtime, or using it as a raw-model proxy for an external loop**. Do not build credential bridges, bypass quotas, rotate accounts, or promise unlimited cross-agent autonomous delegation.
- **Account access and terms can change**. Verify the vendor's current FAQ before enabling any new orchestrator. Never paste authentication tokens into project files or prompts.
- For **direct Gemini model API use outside Antigravity**, use appropriately billed authorized Google API/Enterprise credentials, **not** the consumer subscription; ADDF never requires that purchase.

## Manual checks before claiming support

- Verify Antigravity opens the intended game repository and loads `.agents/skills/addf-light-games/SKILL.md`.
- Confirm `SECURITY.md` is read first and only permitted paths are opened.
- Research → Design → exact Plan in one visible session, without editing code.
- Ask “switch to Develop” **before** Gate I: no source writes.
- After deliberately approving exact `PLAN.md`, verify limited changes and real test logs.
- Human Gate A stays pending until a playtest and actual verdict.
- Verify another provider can reopen the **same worktree** and resynchronize human approvals; this provider-to-provider test is Stage 7B.3.

**Compatibility is documented, not live-verified.** Stage 7B.3 must record real user/provider results, not infer success from this guide or synthetic tests.

## Sources

- https://antigravity.google/docs/skills
- https://antigravity.google/docs/faq
- https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-antigravity.md
- https://github.com/pingdotgg/t3code/blob/main/docs/user/portable-handoffs.md
