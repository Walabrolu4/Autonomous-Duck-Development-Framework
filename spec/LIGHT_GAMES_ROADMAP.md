# ADDF Light Games — Revised Framework Sprint Roadmap

**Edition:** ADDF Light Games · **Branch:** `ADDF_light_games`  
**Roadmap update:** December 2, 2026 · **Scope:** tracked live-test deferral, Stage 8 exploratory design only  
**Decision:** Add **Stage 7B — Continuous-Session and Cross-Provider Compatibility** before Stage 8 branding. Keep the existing stage numbering and independent original-ADDF `main` branch.

> **Status/authority:** This roadmap reflects the human's request to reschedule the compatibility work before branding. It does **not** constitute Gate I authorization to execute any Stage 7B technical plan, edit source code, install tools, publish a site, or change subscription authentication. Every Stage 7B sprint ends with human verification and permission to advance. These are **framework development sprints**, not `sprint-NNN` files inside a user's game project.

## 1. Updated release sequence

| Stage | Milestone | Status | Exit / next gate |
| --- | --- | --- | --- |
| 0 | Set up separate `ADDF_light_games` branch | **Approved / complete** | Preserve original `main` |
| 1 | Framework philosophy, roles, lifecycle and gates | **Approved / complete** | Normative specification |
| 2 | Repository architecture and project/sprint file contracts | **Approved / complete** | Six core files, three sprint contracts |
| 3 | Starter Kit and Quick Start | **Approved / complete** | Initial game-project setup |
| 4 | Agent-neutral prompts and optional provider adapters | **Approved / complete** | Existing adapters still optional |
| 5 | Pilot games and end-to-end test artifacts | **Approved / complete** | Automated tests; first-hand human playtest later reported; provider trials tracked separately |
| 6 | Read-only validator and branch-only CI | **Approved / complete** | Structural and synthetic policy checks |
| **7A** | Complete Markdown wiki and generated `MANUAL.md` | **Implemented / formal stage review pending** | Documentation and manual drift checks; human sign-off still required |
| **7B.1** | **Continuous-session workflow controller** | **Implemented candidate / manual review pending** | Router, prompts, starter instructions and static checks; human verifies live same-chat mode changes |
| **7B.2** | **Provider-neutral skills and optional integrations** | **Implemented candidate / manual review pending** | One canonical shared skill, Codex + Google Antigravity + optional T3 documentation; user tests pending |
| **7B.3** | **Same-thread compatibility test, regression coverage and documentation refresh** | **Implemented candidate / live review pending** | New synthetic tests, reproducible live matrix, 46-chapter wiki/manual; actual Codex/Gemini session remains unverified |
| **8** | Branding and ADDF Light Games logo | **Play Circuit selected (Gate D direction); refined responsive SVGs drafted / final art review pending** | Play Circuit chosen; review responsive assets and obtain final artwork approval before Stage 9 |
| 9 | Light-specific website and distribution | **Not started** | Separate preview, no accidental full-ADDF site overwrite |
| 10 | Final installation, cross-provider and release acceptance | **Not started** | v1.0 readiness and explicit release authorization |

**Updated owner decision (December 2, 2026):** Defer the Stage 7A–7B **live/manual tests**, track them in [the Light backburner](LIGHT_GAMES_BACKBURNER.md) and [GitHub issue #4](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/issues/4), and **continue Stage 8 exploratory branding**. This explicitly supersedes the earlier scheduling constraint for reversible design concepts **only**. It does **not** approve 7A–7B, waive human D/I/A gates, authorize final brand publication, or permit v1.0/Stage 10 release claims while required verification remains open. A new stage number is unnecessary; the old Branding Stage 8, Website Stage 9 and Release Stage 10 retain their identities.

## Current backburner and Stage 8 exception

- **Backburner issue:** https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/issues/4
- **Tracked pending items:** [LIGHT_GAMES_BACKBURNER.md](LIGHT_GAMES_BACKBURNER.md), BL-001 through BL-007
- **Current permission:** Stage 8 exploratory brand direction and draft assets only, with **human Gate D not yet granted**. Stage 9 public website and Stage 10 release remain separate work with independent approval.
- **Outstanding evidence:** Real Codex, Antigravity and T3 same-thread handoff, stale/denied Gate I, human playtest; none should be marked passed due to CI.
- **Release truth:** Brand design is separable from software compatibility. A logo can be drafted while a runtime integration remains unverified. No public “verified Codex ↔ Gemini” claim until supported by actual live checks.

### Stage 8 brand concept candidate

The first Stage 8 draft now includes:
- [Brand direction brief](../branding/light-games/BRAND_DIRECTIONS.md): identity goals, inherited ADDF palette/typography, accessibility and selection criteria
- [Play Circuit](../branding/light-games/concepts/play-circuit-lockup.svg): an evolution of the original duck and circuit mark into a playable game symbol
- [Pixel Duck](../branding/light-games/concepts/pixel-duck-lockup.svg): a stronger sprite/gamepad-inspired alternative
- [Draft token stylesheet](../branding/light-games/tokens.draft.css) and [Stage 8 human Gate D review](../branding/light-games/STAGE_08_REVIEW.md)
- [Stage 8 static safety and SVG tests](../scripts/tests/test_brand_concepts.py), to be checked in branch-only CI

These assets are **drafts**, not accepted final branding. No public website, previous brand file, or protected `main` source is updated. Owner selects one direction (or requests revision) **before final responsive logo variants and Stage 9**.

## 2. Why this is a separate pre-branding stage

The user's live fresh-session Codex → Gemini exercise reportedly passed **all six handoff checks**. However, the user identified substantial interaction friction: switching workflow modes or agents should not require a **new visible conversation**. Those reported results establish useful **user-reported fresh-session handoff evidence**, not verified support for same-thread provider switching.

The current framework already permits one agent to perform Research, Design and Develop roles. Its nine distinct prompts and “stop/next prompt/new session” language nevertheless encourage a fragmented experience. Change the **default interaction routing**, not the three human gates or their authorization semantics.

The central experience becomes **one game project, one visible conversation, many safe modes**. A T3 Code model switch may create a provider-specific *internal* session under the same visible conversation; the incoming model must reconcile actual project files and approval evidence even if the UI shares chat context. A framework cannot force an unsupported host to retain a visible thread.

## 3. Sprint 7B.1 — Continuous-session workflow controller

**Goal:** One AI should move between Research → Design → Plan → Implement → Refine → Acceptance during the **same conversation** after the required human interactions, without repeatedly invoking a different prompt or starting over.

**Intended modifications:**
- `spec/FRAMEWORK_SPEC.md`, `spec/WORKFLOW_STATES.md`, `spec/APPROVAL_POLICY.md`: state explicitly that **gate stop = pause for human in the current conversation**, not forced session termination. Keep lifecycle stages and capabilities distinct.
- `starter-kit/minimal/AGENTS.md`: default to continuous conversation; auto-route the *next safe capability* from verified state and latest human request. Still honor `SECURITY.md` first and scope/gate boundaries.
- `prompts/LIGHT_GAMES.md`: identify a **single entry point** and clarify that the nine prompts are internal reusable procedures, not nine mandatory separate conversations.
- Add a provider-neutral `prompts/ROUTE.md` (or equivalent shared router) that selects workflow action from `STATE.md`, the active sprint, actual approvals, and human request. Routing does **not** authorize implementation.
- Review/edit `prompts/START.md`, `DISCOVER.md`, `RESEARCH.md`, `DESIGN.md`, `PLAN.md`, `IMPLEMENT.md`, `REFINE.md`, `ACCEPT.md`, `RESUME.md` so transitions stay in the same chat by default.
- `QUICK_START.md`: replace “open a new session to change modes” implication with a concrete same-chat script and one-command continuation.
- Avoid new mandatory `STATE.md` keys unless a real test proves they are necessary. Existing `lifecycle_stage`, `sprint_status`, Gate D/I/A records and `plan_revision` should suffice. Do not add a redundant “current model” authority field.

**Required scenarios:**
1. Same conversation: Research → Design → Plan; agent pauses for actual Gate D/I messages, then resumes in-place.
2. A user asks “switch to Develop” without approved Gate I; agent **refuses source edits** but stays available in the same chat.
3. Exact authorized Gate I permits only named paths/commands; the agent may enter Develop **in that same chat**.
4. Switching Develop → Research for investigation does not grant new implementation authority or rewrite the approved plan.
5. The user can request a new design direction without accidentally keeping stale Gate I; the agent marks scope invalid and requests new approval.
6. A test's passing status never becomes Gate A. Only actual human acceptance closes the sprint.

**Sprint exit:** The human verifies behavior and reviews changes. **Stop before 7B.2.**


### Stage 7B.1 implemented candidate (December 1, 2026)

- [Single-session router](../prompts/ROUTE.md) and same-chat wording in the nine existing prompts, minimal starter kit, normative state/gate specifications, and Quick Start have been drafted on `ADDF_light_games`.
- [Static contract tests](../scripts/tests/test_continuous_session.py) and [live test matrix](../examples/STAGE_7B1_CONTINUOUS_SESSION_TEST.md) have been added; **passing automated checks are not a live provider compliance claim**.
- [Stage 7B.1 human review](../scripts/STAGE_7B1_REVIEW.md) is required. Stages 7B.2, 7B.3 and Branding have not been authorized.
- The separate formal sign-off for Stage 7A remains pending; keep that status visible rather than silently assuming acceptance.

## 4. Sprint 7B.2 — Subscription-first, provider-neutral adapters

**Goal:** A game project works with **Codex only, Gemini/Google Antigravity only, both, or manual chat**, with Claude Code and OpenClaw strictly optional. T3 Code is an optional interface, **not a dependency** or an approval authority.

**Intended modifications:**
- Preserve one canonical neutral workflow/skill contract, with provider skills as thin host-specific adapters. Avoid maintaining competing gate logic.
- Update `integrations/codex/` and `integrations/LIGHT_GAMES.md` to describe continuous-session routing and host-neutral files.
- Add a **Google Antigravity** adapter/instructions, using only first-party or currently supported authentication/integration surfaces; do not create OAuth/token proxies, scrape session credentials, or assume consumer subscription access is transferable.
- Add an **optional T3 Code usage guide** for same-visible-thread model switches, provider setup, workspace/worktree verification, and local safety/supervision settings. Its exact feature and account compatibility must be confirmed against the installed version and current official docs.
- Retain `integrations/claude-code/` and `integrations/openclaw/` as **optional**; neither may be required for normal onboarding.
- Keep separate host permission prompts and ADDF's **human Gate I** conceptually independent.

**Acceptance:** A plain Markdown game project can follow a full sprint using a single provider; available host adapters do not force purchase of extra API credits. Document unsupported authentication/switching combinations honestly. No unverified promise that OpenClaw, T3 Code or Antigravity can autonomously share all consumer subscriptions.

**Sprint exit:** Human reviews integration design and tests that can be genuinely run. **Stop before 7B.3.**

### Stage 7B.2 candidate implementation (December 1, 2026)

- [Canonical shared skill](../integrations/shared/skills/addf-light-games/SKILL.md) installs at the same `.agents/skills/addf-light-games/SKILL.md` project location for Codex and Google's official Antigravity; no provider-specific duplicated skill needed for these two agents.
- [Optional T3 Code](../integrations/t3-code/README.md), [Antigravity](../integrations/antigravity/README.md) and [Codex](../integrations/codex/README.md) instructions explain native account sign-in, one visible conversation where supported, worktree checks and the distinction between host permissions and the human Gate I.
- [Integration matrix](../integrations/LIGHT_GAMES.md) preserves provider-independent manual chat; Claude and OpenClaw remain optional; personal Google entitlements are not handled by credential proxies.
- [Stage 7B.2 review checkpoint](../scripts/STAGE_7B2_REVIEW.md) and [static tests](../scripts/tests/test_provider_neutral_integrations.py) separate authored compatibility from live user-verified provider authentication and cross-provider handoffs.
- **Do not claim** that either real provider or T3 Code has been installed, signed into, or successfully run by this repository change. Human review is still required, and Stage 7B.3 has not begun.

## 5. Sprint 7B.3 — Live compatibility, validator coverage and documentation synchronization

**Goal:** Verify the interaction promises end to end and ship coherent documentation **before branding starts**.

**Tests to add and execute where tools permit:**
- **Same model, same visible conversation:** full Research → Design → approved Plan → Implement → Refine → human Gate A with no chat restart.
- **Codex → Gemini and Gemini → Codex in the same T3 Code visible thread:** incoming provider reads the current project, verifies Gate D/I/A and worktree; no manual transcript paste. Distinguish *visible thread* from per-provider internal session.
- **No Gate I:** a model-switch or mode-switch cannot turn an unapproved plan into source edits.
- **Stale Gate I:** changed plan revision, commands, paths, dependencies, risks or unexpected worktree state forces re-approval even if chat history asserts otherwise.
- **Scope containment:** a model may only modify exact authorized files/commands; out-of-scope change stops safely.
- **No self-acceptance:** technical tests leave Gate A pending until human playtest.
- **Manual-chat fallback:** no installed provider-specific skill is needed to work in Research/Design and prepare proposed Markdown.
- **Single-provider fallback:** if T3 Code is unavailable or its version cannot support same-thread switches, a native Codex-only or Gemini-only full sprint still works.

**Test provenance:** Mark *executed and witnessed*, *user-reported*, *automated synthetic*, *documentary only* and *not tested* separately. A prompt/document change by itself is not a successful live LLM run.

**Verification and documentation changes:**
- Extend `examples/` with same-conversation and same-thread scenarios and exact expected outcomes.
- Add synthetic routing/gate boundary tests; update `scripts/` validator only for real new contract rules, without claiming it authenticates human consent.
- Update `docs/light-games/` wiki guidance (first session, prompt catalog, handoff, Codex, optional provider adapters, FAQ and limitations) and the ordered `manifest.txt` as needed.
- Include the **Remote Development and Access** guide (`docs/light-games/reference/remote-development.md`) as a required framework reference chapter, with iPad + T3 Code + VS Code remote setup, Git worktree verification, private preview/port forwarding, approved test execution, streamed-engine caveats, source-control safety, security and Gate A playtest evidence. Remote software and any per-game runbook remain optional.
- Test remote-access workflow examples by distinguishing documentation-only guidance, automated checks and actual human device/host trials. Do not mark remote iPad, preview or native engine streaming verified without a real run.
- **Regenerate root `MANUAL.md` from source wiki** using `python3 scripts/build_light_manual.py --write`; CI must pass `--check --verify-links`.
- Update Light-only CI/regression coverage and a Stage 7B review checklist; leave inherited full ADDF site and `main` unchanged.

**Sprint exit:** The human ultimately reviews the actual provider tests and approval boundaries before **Stage 10 release**. By the December 2 owner exception, **reversible Stage 8 branding concepts may proceed** while live tests remain explicitly deferred; passing them is still required for unqualified compatibility/release claims.

### Stage 7B.3 candidate implementation (December 2, 2026)

- Four new canonical wiki chapters cover [continuous sessions](../docs/light-games/guides/continuous-session.md), [Google Antigravity](../docs/light-games/agents/antigravity.md), [optional T3 Code](../docs/light-games/agents/t3-code.md) and [honest cross-provider test evidence](../docs/light-games/quality/cross-provider-testing.md); existing wiki chapters and navigation were synchronized.
- The ordered wiki `manifest.txt` and generated `MANUAL.md` now include **46 chapters**. Documentation must pass deterministic build/link drift checks before the candidate is considered validated.
- The [manual compatibility matrix](../examples/STAGE_7B3_COMPATIBILITY_MATRIX.md) specifies bidirectional **Codex → Antigravity → Codex** same-visible-T3-thread trials; missing/stale Gate I, worktree mismatch, command replay, genuine Gate A, single-provider fallback and optional iPad review scenarios.
- The [synthetic reference policy](../examples/tests/provider-handoff-policy.cjs), [Node regression tests](../examples/tests/provider-handoff-scenarios.test.cjs) and [Python documentation checks](../scripts/tests/test_compatibility_docs.py) provide **structural/model-only**, not live provider, evidence.
- [Stage 7B.3 human review](../scripts/STAGE_7B3_REVIEW.md) records that actual provider authentication, same-thread transitions, authorized game changes and human playtest results are **not tested**. These require the user's device, provider account and deliberate consent.
- **Post-stage decision:** The owner has since authorized **Stage 8 exploratory branding only** despite pending live checks. Website publication, merge into `main`, additional provider login, release approval and claims of tested compatibility remain unauthorized.

## 6. Change and non-change boundaries

**Core behavior to change:** routing/continuation wording and skill discovery so mode transitions and human responses happen within an ongoing conversation. Provider changes require *lightweight state re-verification* but not a new visible conversation when the host supports it.

**Preserve exactly:** Five lifecycle stages; Research, Design and Develop permissions; Gate D/I/A; precise plan revision and special-effect approval; six core Markdown files; three-file active sprint pack; safety-first read order; no fake test or human evidence.

**Out of scope for Stage 7B:** Branding/logo, public website, production deployment, merging Light into `main`, mandatory T3 Code/OpenClaw/Claude dependencies, an always-on autonomous coordinator, unauthorized account/credential sharing, and changing the user's installed subscriptions.

**Automatic status:** None of 7B.1/7B.2/7B.3 is implemented or approved just because this roadmap was updated. The existing Stage 7A wiki/manual is not automatically re-approved by this new plan.

## 7. Human review and stage boundary

The human requested this roadmap change **before branding**. The plan is now the proposed Stage 7B execution sequence, not a blanket authorization to implement all three sprints at once.

**Next step:** Stage 7B artifacts are implemented, with live/manual reviews deferred in [BACKBURNER](LIGHT_GAMES_BACKBURNER.md). Proceed with reversible **Stage 8 brand concepts**, request the human's Gate D design selection, and keep the required live checks open before Stage 10. Do not conflate a future branding approval with retrospective Stage 7B compatibility acceptance.

## Related source documents

- [Framework specification](FRAMEWORK_SPEC.md)
- [Workflow states](WORKFLOW_STATES.md)
- [Approval policy](APPROVAL_POLICY.md)
- [Project file contracts](PROJECT_FILE_CONTRACTS.md)
- [Sprint file contracts](SPRINT_FILE_CONTRACTS.md)
- [Current prompt catalog](../prompts/LIGHT_GAMES.md)
- [Integration directory](../integrations/LIGHT_GAMES.md)
- [Light wiki home](../docs/light-games/index.md)
- [Generated manual](../MANUAL.md)

### Stage 8 direction update — December 2, 2026

Owner selected **Play Circuit** (direction A) for the ADDF Light Games edition, satisfying the **brand-direction choice** at Gate D, not final design acceptance. Responsive candidates (primary, tiny icon, horizontal, reversed, monochrome) and the [brand usage guide](../branding/light-games/PLAY_CIRCUIT_GUIDE.md) are committed for review. [Review checkpoint](../branding/light-games/PLAY_CIRCUIT_REFINEMENT_REVIEW.md) records unperformed size/browser/security checks. Stage 7 live compatibility remains **deferred, not passed** in [issue #4](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/issues/4). No Stage 9 release/website authorization is implied.
