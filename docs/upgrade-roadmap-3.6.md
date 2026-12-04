# ADDF 3.6 — Upstream improvement implementation roadmap

**Source:** Lessons from `ADDF_light_games`; **target:** original ADDF main framework. **Working branch:** `ADDF_3_6_improvements`. **Status:** Candidate implementation for review, no release or merge.

## Phase 1 — Workflows and authorization
- Introduce a continuous-conversation router without dropping three modes, Level 0–4, existing dry-run format or human sprint review.
- Add explicit D/I/A evidence definitions and invalidate stale implementation permission.
- Test negative cases before updating normative root contracts in a subsequent reviewed migration.

## Phase 2 — Validator and CI
- Introduce a stdlib-only, read-only contract validator for **original main** project-brain files.
- Validate mandatory structure, relative links, exact-plan approval records and consistency, with errors/warnings separately categorized.
- Add synthetic regression tests and branch-only CI. No test asserts that a human actually approved.

## Phase 3 — Starter-kit tiers and guided discovery
- Keep `starter-kit/blank/` as the canonical full kit and example-filled kit untouched.
- Provide `minimal` and `standard` as optional incremental profiles, with migration guidance, never silently discard existing state.
- Add guided discovery that asks only consequential questions and records human decisions.

## Phase 4 — Portable integration and generated docs
- Add a provider-neutral skill and opt-in provider/host guide. Never claim live Codex, Antigravity or T3 same-thread compatibility based on syntax tests.
- Add deterministic wiki-to-manual generation with source manifest and drift check; preserve existing main documentation and legacy links.

## Acceptance before merging into main
- [ ] CI passes on this branch.
- [ ] Human reviews and accepts changed permission-mode wording.
- [ ] Existing full ADDF workflows are not reduced to the Light Games game contract.
- [ ] Minimal/standard tier migration and release claim review completed.
- [ ] Provider compatibility described accurately; live tests remain unverified wherever not performed.
- [ ] Merge/release occurs only after explicit review, not merely because a PR exists.

## Release blockers and open items
- Live same-thread provider tests from Light are still deferred in [issue #4](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/issues/4).
- Verification of new main-compatible guided workflows with a real user and cross-provider worktree has not been performed.
- Public version remains 3.5 until human release authorization.
