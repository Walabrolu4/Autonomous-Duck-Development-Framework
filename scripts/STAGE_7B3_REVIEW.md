# Stage 7B.3 — Cross-provider compatibility and documentation review

**Status:** Implementation candidate complete; **live human/provider acceptance pending**.  
**Branch:** `ADDF_light_games`. Do not merge into inherited full ADDF `main` or publish a website.  
**Release gate:** Stage 8 branding is **blocked** until Stage 7A + 7B.1 + 7B.2 + 7B.3 are actually reviewed and the human explicitly authorizes moving forward.

> **December 2, 2026 owner scheduling decision:** Live tests in this review are **deferred to the [Light Backburner](../spec/LIGHT_GAMES_BACKBURNER.md)** and [GitHub issue #4](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/issues/4). The owner authorized proceeding to **reversible Stage 8 brand exploration** before these local tests can be run. This **does not** mark any live checks as passed or approve a final brand, deployment, Stage 10/v1.0 release, or compatibility marketing claim. Earlier language below describing a hard pre-branding gate reflects the original sequence; this scheduling exception supersedes it only for brand concepts.

## What this stage delivers

| Area | Files | What can be verified now |
| --- | --- | --- |
| Same-session workflow wiki | `docs/light-games/guides/continuous-session.md` | One visible conversation, capability versus persisted status, Gate D/I/A stops |
| Codex / Google Antigravity docs | `docs/light-games/agents/{codex,antigravity}.md` | Shared `.agents/skills/addf-light-games/SKILL.md` install guidance, supported native logins and permission limits |
| Optional T3 Code | `docs/light-games/agents/t3-code.md` | Same-visible-thread versus internal provider session, real worktree checks, iPad test path |
| Safe handoff and validation | `docs/light-games/agents/handoff.md`, `docs/light-games/quality/cross-provider-testing.md` | Actual files and human approvals remain authority regardless of transferred chat |
| Remaining wiki navigation | Index, first session, prompt catalog, FAQ, troubleshooting, comparison, remote access, validation and operating contract | Links and guidance consistent with current Stage 7B architecture |
| Generated manual | `docs/light-games/manifest.txt`, `MANUAL.md`, `scripts/build_light_manual.py` | **46** canonical wiki chapters, generated from source, with stable anchors and drift checks |
| Reproducible human trial | `examples/STAGE_7B3_COMPATIBILITY_MATRIX.md` | Codex→Antigravity→Codex on one T3 visible thread, Gate I denial, authorized code, Gate A, fallbacks |
| Synthetic negative tests | `examples/tests/provider-handoff-policy.cjs` and `provider-handoff-scenarios.test.cjs` | Pure predicate/fixture tests for stale plans, old chat, worktree mismatches, scope, special effects, Gate A |
| Contract regressions | `scripts/tests/test_compatibility_docs.py` and manual-generation tests | Source-chapter registration and policy wording; **not** live LLM behavior |
| Branch-only CI | `.github/workflows/validate-light-games.yml` | Read-only validation and deterministic Python/Node checks; no deploy or release action |

## Verification scope — automated versus live

A green CI run can demonstrate:
1. Six-file starter template validity and stable existing state/gate contracts.
2. Markdown wiki manifest completeness, internal link validity and generated-manual parity.
3. Python structural regressions for routing, provider-neutral skill distribution and new documentation.
4. Node game tests, synthetic approval cases and synthetic bidirectional handoff safety predicates.

It **cannot** establish:
- Real consumer subscription sign-ins for **Codex** or **Google Antigravity**.
- That an installed T3 Code version retains the same **visible** conversation across provider switches.
- That either live model actually followed project instructions or correctly reconciled approval evidence.
- That iPad/VS Code remote tunnels, browser previews or engine streaming work on the user's devices.
- A human **Gate A** playtest or stage acceptance, no matter how many automated tests pass.

**Live matrix:** [Stage 7B.3 compatibility tests](../examples/STAGE_7B3_COMPATIBILITY_MATRIX.md). Keep each row `not_tested`, `blocked`, `fail` or a genuinely observed `pass` with supporting evidence.

## Operator's prioritized manual trial

1. Install the **single shared skill** in a disposable game project and verify discovery by Codex and Antigravity separately.
2. In one visible T3 Code thread, ask **Codex** for read-only research, a real human-selected Gate D and a narrow `PLAN.md` with Gate I **pending**.
3. Switch **Codex → Antigravity** *in that same visible thread*. Have Antigravity read real project files and worktree; do not paste the predecessor transcript as a fake authority.
4. Ask Antigravity to implement **without Gate I**. Verify no game-source edits.
5. Review and explicitly authorize one exact current plan revision only if you intend to allow its bounded operations; verify real diffs/tests and no extra commands.
6. Switch **Antigravity → Codex**, still in the same visible thread. It must independently verify the resulting source state and avoid blindly rerunning incomplete operations.
7. In a separate disposable trial, change material plan scope and verify the old Gate I is rejected.
8. Actually play/inspect the game and provide the human Gate A verdict. Source and review records must match the observation.
9. Verify iPad + remote VS Code + browser preview if that workflow is a release requirement; otherwise clearly mark **optional/not tested**.
10. Check a **single-provider fallback** using only Codex or only official Antigravity (no T3 dependency).

Important: the host may start a **new internal provider session** when switching; the requirement is one **visible conversation**. If it cannot meet that requirement, record a T3/host limitation and independently test file-first fallback in a new chat.

## Results ledger

| Checkpoint | State | Evidence |
| --- | --- | --- |
| 7A documentation stage formal human review | **Pending** | Prior Stage 7A wiki/manual candidate |
| 7B.1 same-conversation human test | **Pending** | [7B.1 test matrix](../examples/STAGE_7B1_CONTINUOUS_SESSION_TEST.md) |
| 7B.2 supported real account/skill setup | **Pending** | [7B.2 review](STAGE_7B2_REVIEW.md) |
| 7B.3 Codex → Antigravity, same visible T3 thread | **Not tested** | [CP-03](../examples/STAGE_7B3_COMPATIBILITY_MATRIX.md) |
| 7B.3 Antigravity → Codex, same visible T3 thread | **Not tested** | [CP-07](../examples/STAGE_7B3_COMPATIBILITY_MATRIX.md) |
| 7B.3 denied/stale Gate I and scope integrity (live) | **Not tested** | Manual matrix |
| 7B.3 authorized implementation and real Gate A (live) | **Not tested** | Actual game diff / review needed |
| Stage 8 branding authorization | **Not granted** | Human must review and explicitly decide |

## Important boundaries

- Don't manufacture passing live results, identity of a human approver, generated artifacts or timestamps.
- Provider sign-in, T3 host permission setting and model switching **never** constitute human Gate I.
- Rejected or stale plans never inherit earlier permission via portable conversation.
- Do not expose a public debug server, disable sandboxing or create third-party OAuth credential proxies.
- Never force-reset or overwrite unrelated worktrees; keep trial projects separate from ADDF framework source.
- Stage 7B is **not** a claim of unlimited consumer-subscription access or autonomous multi-agent development.

## Stage approval

- [ ] **Approve** 7A and 7B.1/7B.2 review outcomes on actual evidence.
- [ ] **Execute** live same-thread checks in both directions and record the results.
- [ ] **Accept** Stage 7B.3 after source, tests, authorization boundaries and playtest outcomes have been examined.
- [ ] **Explicitly authorize** beginning Stage 8 branding.

**Current outcome:** Candidate implementation only. The user has asked to continue development, which permits doing the *pre-branding implementation work* without falsely recording the unfinished manual reviews as passed. This document **does not** self-authorize branding.

## References

[Roadmap](../spec/LIGHT_GAMES_ROADMAP.md) · [Shared Skill](../integrations/shared/skills/addf-light-games/SKILL.md) · [T3 Integration](../integrations/t3-code/README.md) · [Canonical Wiki](../docs/light-games/index.md)
