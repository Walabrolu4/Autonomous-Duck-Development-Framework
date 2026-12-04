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
