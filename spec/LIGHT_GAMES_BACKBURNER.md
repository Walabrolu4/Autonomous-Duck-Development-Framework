# ADDF Light Games — Backburner and Deferred Validation

**Last decision:** December 2, 2026 · **Owner instruction:** Defer live tests until later and continue with Stage 8 **brand exploration**.  
**Tracking issue:** https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/issues/4  
**Status:** Deferred, **NOT passed**, NOT cancelled. Do **not** close this because automated CI turns green.  
**Branch:** `ADDF_light_games` · **Scope:** Framework release readiness; does not alter the six-file game-project contract.

## Highest-priority backburner: human/provider compatibility

| ID | Deferred action | Current evidence | When to revisit |
| --- | --- | --- | --- |
| BL-001 | Stage 7A human review of complete Light wiki/manual and documentation usability | 46-chapter wiki/manual authored; human review **pending** | Before claiming completed documentation acceptance |
| BL-002 | Stage 7B.1 live single-provider workflow: Research → Design → exact Plan → Develop → Refine → human Gate A **in one visible thread** | Text/schema tests only; human same-thread pass **pending** | Before release |
| BL-003 | Stage 7B.2 actual Codex and **unmodified Google Antigravity** subscription-supported sign-in and shared skill discovery | Provider guidance and shared skill authored; live provider behavior **not tested** | Before claiming consumer account integration |
| BL-004 | Stage 7B.3 **Codex → Antigravity → Codex** in the same visible T3 Code thread | Synthetic reference tests, not actual provider switching | Before claiming cross-provider same-thread compatibility |
| BL-005 | Gate security failures: missing/stale Gate I, added files/commands, worktree mismatch, command replay and human-only Gate A | Synthetic test coverage; live negatives **not tested** | Alongside BL-004 |
| BL-006 | Real player verification: play a test game and record actual Gate A verdict | Human playtest of this new cross-provider workflow **not tested** | Before Stage 10 release |
| BL-007 | Optional iPad remote stack (T3 + VS Code + private preview / Unity streaming) | Reference guide authored; user device test **not tested** | Before advertising iPad as verified end-to-end, not necessarily core release blocker |

## Decision: Stage 8 may proceed, without falsifying Stage 7

The project owner explicitly asked to **put the live tests on the backburner and continue**. Interpret this as authorization for **reversible Stage 8 branding concepts and design documentation**, not as certification of the Stage 7A/7B tests.

- **Allowed now:** exploratory identity directions, palettes, draft duck marks/wordmarks and brand guide proposals in Light-only directories.
- **Still gated:** selecting a final brand direction (human Gate D); publishing/stamping the logo as approved; website/deployment; Stage 10/v1.0 compatibility and release claims. Further production assets/site changes require their own reviewed scope.
- **No retrospective passing status:** a GitHub Actions green badge can verify static/synthetic checks but cannot substitute for live login, T3 provider switching, or human acceptance.
- **No automatic reminders or background access:** the issue and this file are the durable reminder. Return whenever the owner is able to use local subscriptions and T3 Code.

## Test material, ready to run later

- [7B.1 single-conversation manual test](../examples/STAGE_7B1_CONTINUOUS_SESSION_TEST.md)
- [7B.2 provider review checklist](../scripts/STAGE_7B2_REVIEW.md)
- [7B.3 full same-thread compatibility matrix](../examples/STAGE_7B3_COMPATIBILITY_MATRIX.md)
- [7B.3 review](../scripts/STAGE_7B3_REVIEW.md)
- [Remote development guide](../docs/light-games/reference/remote-development.md)

## Completion checklist

- [ ] Record each provider build/version, user-observed thread changes and exact worktree paths, without secrets.
- [ ] Demonstrate both directions of same-visible-thread provider switching, if the host supports them; otherwise document limitation and fallback truthfully.
- [ ] Verify blocked source edits before Gate I, stale plan rejection, and no silent command or scope expansion.
- [ ] Record human-played acceptance and evidence in a disposable game project.
- [ ] Document unsupported subscription/runtime combinations.
- [ ] Human signs off on deferred stages; close issue #4 only after those outcomes are actually observed.
- [ ] Confirm Stage 10 release review accounts for any remaining known limitations.

**Review rule:** Deferred does not equal successful and does not disappear when work proceeds to branding. All outstanding checks remain visible here, in issue #4, and in the Light roadmap.
