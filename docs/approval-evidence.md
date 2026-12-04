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
