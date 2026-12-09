# ADDF 3.6 — Review Manual Preview

> Candidate documentation assembled from original ADDF and proposed 3.6 addenda.
> This is not an approved 3.6 release or a replacement for the canonical wiki.

## Chapter 1: docs/approval-evidence.md

# Design, Implementation and Acceptance Evidence — proposed ADDF 3.6

This guidance layers onto the existing ADDF 3.5 rules; it does not weaken the original Level 0–4 permission scheme.

| Gate | Who decides? | Evidence | Invalid examples |
| --- | --- | --- | --- |
| D — consequential design | Human | `DECISIONS.md` record linking alternatives and choice | Agent recommendation, passive acknowledgement |
| I — implementation scope | Human | Approved exact `dry_run.md` and `blueprint.md` revision, permission level, file/command/dependency set | "Continue", stale approval, passing CI, host tool permission |
| A — final acceptance | Human | `human_review.md` dated human verdict and review context | Green tests, self-approval, inferred playtest |

## Revision-sensitive Gate I
Record the exact plan/dry-run revision and scope when asking permission. An implementation may proceed only if the current artifacts still match: approved paths, operations, dependencies, commands, external effects, risk tier, and current branch/worktree. Any material change requires a new scoped dry run and human approval. When in doubt, return to Level 0.

Never merge, publish, spend, contact outside parties, use secrets, or perform destructive operations without corresponding specific authorization.

## Release truth
Keep **proposed**, **implemented**, **CI verified**, **human verified**, **deferred**, and **released** distinct. A deferred check remains open with an owner, reason and revisit trigger. An automated validator confirms recorded file structure, not the authenticity of the human's intent.

## Compatibility
Main's current three modes, required dry run, permission levels, 11-step sprint loop and review files stay authoritative. This page adds terminology and better evidence handling, not a new unapproved source of permission.

## Optional machine-auditable Gate I record (candidate)

The existing seven-section ADDF 3.5 dry run remains authoritative and unchanged. For projects opting into 3.6 evidence checks, append a separate `## Implementation Authorization` section to the sprint's `dry_run.md` **after** the human has reviewed the exact plan. An example *pending* record is:

~~~md
## Implementation Authorization
**Status:** pending
**Plan Revision:** revision-2
**Permission Level:** 1
**Reviewer:** pending
**Date:** pending
**Scope Reference:** sprint_001/blueprint.md revision-2
~~~

Record `Status: approved` **only upon actual human approval** matching the required ADDF authorization message. The validator flags an approved record missing a concrete plan revision, permission level (1–4), reviewer, date, or scope reference, and flags a mismatch with the dry-run's stated permission level. It warns that even a complete record is **not independently authenticated**. A pending, rejected, or withdrawn record grants no permissions. A legacy dry run without this optional section is not treated as approved by the validator.

The validator cannot know whether a referenced plan still matches the worktree; agents must compare the real files, commands, dependencies, branch, and human approval before changing source. It cannot authenticate reviewer identity or verify a user's intent.

## Chapter 2: docs/guided-discovery.md

# Guided discovery for general ADDF projects

The model should minimize intake friction without making product decisions for the human. Ask **one consequential question per turn** by default, when the next recommendation depends on it. If the person already supplied the answer, don't re-ask.

## Discovery ladder
1. Define the real user/problem and the observable outcome.
2. Identify the smallest reversible experiment or bounded improvement.
3. Offer meaningfully different options and tradeoffs (cost, performance, accessibility, security, maintenance).
4. Separate unknown facts from assumptions, choosing research when evidence is missing.
5. Ask for a human design choice when architecture, user behavior, spending or risk changes materially.
6. Record actual decision evidence in `DECISIONS.md`; keep unresolved items in `QUESTIONS.md` or `RISKS.md`.
7. Prepare the exact sprint pack and Level 0 dry run before any implementation authorization.

Do not produce an invented survey or dozens of questions by default. Do not confuse a chosen design with permission to edit code. Never infer approval from silence or automated test results.

## Chapter 3: docs/upgrade-roadmap-3.6.md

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

## Chapter 4: starter-kit/TIERS.md

# ADDF 3.6 — Starter kit profiles (proposed)

**Existing canonical kit:** `starter-kit/blank/` is unchanged, and remains the complete ADDF 3.5 baseline. These profiles now have **candidate deterministic generators** that copy unmodified canonical files into a new directory. They are not separately approved file-contract schemas or certified host integrations.

| Profile | Best for | Start from |
| --- | --- | --- |
| Minimal | Small experiments or short prototypes | [minimal profile](profiles/minimal.md) |
| Standard | Typical independent software projects | [standard profile](profiles/standard.md) |
| Full | Mature, regulated, long-lived or complex systems | Existing `blank/` + feature/release cycles |

All profiles retain Research, Design, Develop, permission levels 0–4, dry run and human final review. In the minimal profile, optional documentation may be written *on demand*, but no implementation is authorized without its sprint pack and dry run.

## Migration requirements
1. Back up the project and review its existing security policy, git state and project contracts.
2. Map existing decisions, approvals, release/feature/sprint artifacts into a proposed new profile **without deleting originals**.
3. Identify missing required files and conflicting state; record differences and obtain approval before migrating.
4. Ensure the selected profile retains the same authorization and human review semantics.
5. Test the migration with a disposable copy, compare files/links, then explicitly approve any deletion or restructuring.
6. Moving from Minimal to Standard/Full is additive; moving downward is a separate destructive-scope migration and is not automatic.

Do not copy Light Games' `GAME.md` or game sprint contracts into the general ADDF schema.

## Candidate generator (new project only)

From the framework repository, run one of:

```sh
python3 scripts/create_addf_starter.py --profile minimal --output /tmp/my-addf-minimal
python3 scripts/create_addf_starter.py --profile standard --output /tmp/my-addf-standard
```

The generator consumes [Minimal](profiles/minimal.manifest) or [Standard](profiles/standard.manifest) file manifests, copies directly from `starter-kit/blank/`, never invokes a provider, and refuses destinations that already exist or reside inside this framework repository. The canonical Full kit remains available by copying `starter-kit/blank/` directly. Both generated profiles contain the original sprint requirements, blueprint, acceptance, dry run, implementation log, human review, and retrospective files, as well as `START_HERE.md`, `DECISIONS.md`, `QUESTIONS.md`, and `RISKS.md` referenced by the canonical operating contract. The original permission rules still apply.

**Important:** The files are still templates. Customize `SECURITY.md`, `AGENTS.md`, `DOMAIN.md`, `STATE.md`, and the sprint pack before use. Add `DECISIONS.md` when a significant decision or new dependency is requested; record `QUESTIONS.md`, `RISKS.md`, and retrospective records when the relevant workflow requires them. Do not consider these profiles production-certified until a real-project migration trial and human review are complete.

## Validate the generated project

Once created and customized, run the validator from the framework checkout, passing the new project directory and the **matching** profile:

```sh
python3 scripts/validate_addf.py /tmp/my-addf-minimal --profile minimal
python3 scripts/validate_addf.py /tmp/my-addf-standard --profile standard
```

These profiles check the corresponding durable project-brain files and sprint contracts. `--profile template` is reserved for unconfigured template fixtures; it skips the human-evidence audits and must not be used to claim a real project's approval state. Warnings about unfilled placeholders are expected until the project is configured. No profile validator authenticates human consent or authorizes implementation.

## Chapter 5: integrations/README.md

# ADDF 3.6 portable integrations (candidate)

The canonical [provider-neutral skill](shared/skills/addf/SKILL.md) encapsulates main ADDF's file-first workflow but does not replace project-specific `AGENTS.md`, `SECURITY.md`, current sprint plans, dry runs or human review.

**Model-neutral:** A compatible assistant may read and follow this plain-text guide. An actual host-specific Skill requires installation according to that host's current documentation and must be checked in a real project before being marketed as supported.

**Providers:** Codex, Antigravity, Claude Code and T3 Code are potential optional adapters. Neither a subscription nor a host permission prompt equals ADDF implementation approval. Never copy credentials between providers, invent OAuth bridges, or claim same-visible-thread switching without firsthand testing.

**Separate truth:** The deferred [Light Games compatibility issue #4](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/issues/4) does not prove any compatibility for original ADDF. This upstream skill is not a verified adapter yet.
