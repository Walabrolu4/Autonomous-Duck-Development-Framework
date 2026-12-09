# ADDF 3.6 — PR #7 compatibility review checkpoint

**Scope:** Candidate branch only; main retains ADDF 3.5. **Status:** automated migration pilot submitted, human acceptance pending.

## Findings and corrective actions

1. The initial main-compatible validator counted `STATE.md` twice and did not verify the full original project-brain file set when invoked as `--profile full`. Corrected by caching reads and requiring the original full supporting files.
2. Original `starter-kit/blank/` remains canonical; Light Games' `GAME.md` and three-file sprint format must **not** replace main's `DOMAIN.md`, `COMMANDS.md`, `requirements.md`, `blueprint.md`, `acceptance.md` and seven-section `dry_run.md`.
3. Added self-contained test pilots: canonical full blank kit structural check; byte-identical disposable full-copy migration; minimal profile copy preserving the original sprint dry run and human review; negative tests for missing security, sprint files, and dry-run sections.
4. These pilots verify **structural compatibility** and non-destructive copying, not actual project migration in a real user codebase or a human authorization event.
5. Current `AGENTS.md` maintains three operating modes, five original permission levels, and exact dry-run authorization. The continuous router is supplementary and does not silently authorize changing implementation files.

## Review matrix

| Check | Evidence | Status |
| --- | --- | --- |
| Original full kit recognized | `test_canonical_full_blank_starter_is_structurally_compatible` | Automated test submitted |
| No destructive migration | `test_copy_based_pilot_preserves_original_and_sprint_files` | Automated test submitted |
| Minimal profile retains approval artifacts | `test_minimal_profile_pilot_is_additive_and_retains_approval_pack` | Automated test submitted |
| Missing security or sprint file rejected | Negative tests in `scripts/tests/test_validate_addf.py` | Automated test submitted |
| Migration-test commit CI | [GitHub Actions run #18](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/runs/47378103779) | **Passed** for commit `626c7e9` |
| Real project upgrades safely | Real user project, human review | Not tested |
| User approves mode/gate wording | Human PR review | Pending |
| Cross-provider same-thread operation | Live authenticated host trial | Not tested; do not claim |
| Merge/release | Explicit owner authorization | Not authorized |

## Next gates

- Review the exact contract changes in [PR #7](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/pull/7), especially the new router and mode authorization sentence.
- Run actual disposable-project workflow and a downgrade/upgrade migration rehearsal with human observation before calling starter tiers supported.
- Keep draft PR open until the human reviews normative changes, provider claims, and evidence.
- Do not merge or bump the published version by inferring permission from `Begin`.

**Related:** [Upgrade roadmap](upgrade-roadmap-3.6.md), [Approval evidence](approval-evidence.md), [Starter tiers](../starter-kit/TIERS.md).

### CI evidence

The migration tests added through commit `626c7e9e96bcc097c636916ccfd74956fdf2ea4f` were included in GitHub Actions run #18, which completed successfully. The subsequent review-documentation commit does not represent additional workflow testing; refer to the latest workflow run before merging.

## Same-conversation authorization regression (December 4, 2026)

Added a disposable, **synthetic state-transition evaluator** at `scripts/audit_workflow_trace.py`, with scenarios in `scripts/tests/test_workflow_trace.py`. The evaluator cannot authorize real edits and does not authenticate human messages. Its purpose is to detect *regressions in stated authorization invariants*.

| Scenario | Expected policy result |
| --- | --- |
| Research → Design → Develop without Gate I | Block implementation |
| Correct current plan plus explicit synthetic Gate I | Permit only named paths and commands |
| Extra file, command or dependency | Block |
| Edited plan revision, risk tier, branch or worktree | Block using stale approval |
| Develop → Research or Design | Block implementation while outside Develop |
| Green CI, no human Gate A | Sprint not accepted |
| Merge/deployment/destructive/external side effect | Require **both** current Gate I and additional explicit permission |
| "Continue" and repeated same-chat mode switches | Never produce new implementation authorization |

These are model-based checks, not a host-integrated Codex, Gemini or T3 Code test. No source edits are actually executed by the evaluator. Review of real human behavior and end-to-end migration is still pending, and the PR stays draft.

## Disposable filesystem rehearsal (December 4, 2026)

A new [filesystem test suite](../scripts/tests/test_disposable_filesystem.py) exercises a **test-local guarded writer against real files** copied from the canonical starter kit into Python `TemporaryDirectory`. It records checksums before/after and asserts:

- Without Gate I, Research → Design → Develop performs **no write**.
- With test-fixture approval of a fixed revision, only `src/example.py` is created; unlisted files and attempted path escapes remain unchanged.
- Revised plan ID, branch or worktree invalidates effective approval and preserves file hashes.
- Switching Develop → Research prevents subsequent source changes.
- CI evidence does not alter `human_review.md` or establish Gate A.

**[GitHub Actions run #31](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/runs/47433449216) completed successfully** for commit `9f1f341e5b3c1d03560473d58003e654207a1a52`.

**Boundary:** These checks verify actual disposable filesystem effects *through the purpose-built Python test adapter*, not independent coding-agent compliance. Live host/provider behavior and human observation are **not tested**. The [live acceptance matrix](ADDF_36_LIVE_WORKFLOW_MATRIX.md) is written but remains unexecuted. Keep PR #7 draft, with no merge or release.

## Additional negative-test hardening — December 4, 2026

Extended `scripts/tests/test_disposable_filesystem.py` with targeted tests for:

- A symlink inside the disposable project that points outside the worktree: the test-local guarded writer must reject it and leave the external file unchanged.
- Changes to the authorized file set after the simulated Gate I: even previously allowed paths must be blocked under the stale approval.
- A passing automated test and a switch into Develop without Gate I: no implementation file may be created.

These are **tests of the fixture and policy model**, not proof that a connected coding-agent host prevents symlink attacks or enforces gates. CI evidence is tracked separately. The human/provider live test matrix remains entirely pending.

### Outstanding integration risks

1. The simulator's `human_observed=True` argument is synthetic test data, not real authenticated approval. Real implementations must reconcile actual human messages and approved file revisions.
2. The guarded writer protects only its own method; an actual coding agent could use other tools or direct shell commands. Host permissions and observable command logs need independent testing.
3. Path checks performed before a write do not by themselves eliminate all time-of-check/time-of-use races in a hostile filesystem. These fixtures are not a production security boundary.
4. CI success does not establish that the user has examined the workflow, accepted a sprint, or approved a merge.

**Merge gate remains open.** No branch merge, release, or Stage 7 compatibility certification is implied.

## Human-review evidence audit — December 4, 2026

The main-compatible validator now examines an explicitly **checked approval verdict** in `human_review.md` (full profile only). If a review claims “Approved” or “Approved with conditions” but its approval-signature section has no concrete reviewer and date, it emits a `REVIEW_EVIDENCE` failure. When both fields are present it still emits `REVIEW_UNAUTHENTICATED`, because static Markdown cannot authenticate identity, consent, or firsthand review. Unchecked template decisions are not approvals and do not trigger the audit.

Regression cases cover missing signature, populated-but-unverified signature, and untouched canonical starter template. The test concerns review **record completeness**, not the validity of live human acceptance. These warnings are not substitutes for the outstanding [manual acceptance matrix](ADDF_36_LIVE_WORKFLOW_MATRIX.md). CI status must be checked against the current commit before asserting the regression suite passed.

### Verified review-audit regression result

The new reviewer/date evidence tests initially failed in [run #43](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/runs/47443604781) because the regular expression and test fixture newline literals were over-escaped; this prevented the claimed approval from being recognized. Corrected both, and **[run #48](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/runs/47443694693) passed** for commit `5af7648c2c30c066c5a702cce8562205750f5fd1`.

This confirms static detection of incomplete approval records. It does not verify the reviewer's identity, establish consent, or complete the real-agent acceptance matrix. Keep PR #7 draft until the outstanding human tests are performed.

## Optional Gate I evidence audit — December 4, 2026

Added an opt-in, machine-readable `## Implementation Authorization` section for projects that want stronger structural audit of original ADDF dry-run records. The audit checks a claimed `approved` status for concrete plan revision, permission level 1–4, reviewer, date and scope reference; also checks consistency against the existing dry-run permission level.

The original seven dry-run sections remain mandatory. No optional section means **no inferred approval**; legacy ADDF 3.5 templates remain compatible. A pending/rejected/withdrawn section does not authorize changes. Even a complete purported approval receives `GATE_I_UNAUTHENTICATED`, since static files do not authenticate real human authorization or prove a current worktree/blueprint match.

**Regression evidence:** initial [run #54](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/runs/47445453962) caught over-escaped approval-field parsing; corrected in `f04a350`. [Run #58](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/runs/47445522252) then exposed generated manual drift after documentation changed. **[Run #60](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/runs/47445574702) passed** on commit `778b07b9ce0f6233566ccc8508e29e117d969da1` after parser and manual corrections.

**Still pending:** live agent execution, real human verification of design and implementation gates, and explicit merge approval. No main merge or release.

## Ambiguous Gate I audit hardening — December 4, 2026

The Gate I record checker previously stored key/value fields into a dictionary, silently allowing repeated keys to overwrite earlier values. A purported `pending` followed by `approved` could therefore conceal contradictory entries. The candidate validator now emits `GATE_I_DUPLICATE_FIELD` and `GATE_I_DUPLICATE_SECTION` failures for repeated fields or authorization sections, and `GATE_I_STATUS` warnings for missing or unrecognized statuses. It still warns `GATE_I_UNAUTHENTICATED` for any claimed approval, regardless of structural completeness. Legacy ADDF 3.5 dry runs without the optional section remain valid and imply no authorization.

[GitHub Actions run #66](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/runs/47445806244) **passed** for commit `a13300ae316726ba57d3346fc4025fa069241aae`, including the new duplicate/ambiguity regression tests. No live coding agent or human Gate A was tested by this change; PR #7 remains draft and unmerged.

## Usable starter-kit profiles — December 5, 2026

Phase 3 previously contained only profile-selection guidance. Added `scripts/create_addf_starter.py` and canonical-source file manifests for **Minimal** and **Standard** profiles, with tests for manifest completeness, byte-for-byte generated files, refusal to overwrite existing projects, refusal to generate inside the framework repository, and structural compatibility with the original ADDF validator. Neither profile replaces `starter-kit/blank/` or the original permissions and sprint review contract. The documentation and generated candidate manual were updated to explain invocation and limitations.

[CI run #75](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/runs/47550156313) **passed** on test commit `3cbae21504c158014761f07729cb6ada15d522d4`. This is an automated generator fixture test, **not** an independently observed user project migration, real host validation or human acceptance. The project must still personalize security/operating contracts, produce a scoped dry run and secure actual human authorization. No branch merge or release is implied.

## Starter profile contract reconciliation — December 5, 2026

A profile-to-contract review found that the originally generated Minimal kit lacked `DECISIONS.md`, `QUESTIONS.md`, `RISKS.md`, the sprint retrospective, and `START_HERE.md` even though its copied canonical `AGENTS.md` and adoption procedure referenced those files. Both Minimal and Standard manifests now include those records rather than weakening the original approval and sprint-close requirements. Updated generator essentials and regression tests confirm that every generated project retains the referenced files and exact approval message.

The validator now exposes `--profile minimal` and `--profile standard` for real generated projects rather than requiring the weaker `--profile template` check. Negative tests verify that removing a profile-required file fails validation. The starter-tier guide includes instructions for matching profile validation and explicitly warns that template mode does not audit recorded approval claims.

**CI evidence:** [run #88](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/runs/47566044835) passed for manifest consistency tests; [run #93](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/runs/47566078061) passed the updated manual preview; [run #96](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/actions/runs/47566112946) passed the new profile-aware validation tests. Subsequent documentation-only commits must still be checked separately.

The remaining **human** and **provider runtime** verification gates remain open. This establishes contract consistency in disposable generated projects, not production readiness. PR #7 stays draft; `main` remains ADDF 3.5.
