# Worked examples

These are synthetic, illustrative records, not completed software, live agent runs or actual verification results. Each uses the same [canonical AGENTS.md contract](https://walabrolu4.github.io/Autonomous-Duck-Development-Framework/templates/AGENTS.md), so it is not duplicated in the examples. The other four core files and each sprint are shown below. Do not treat example approvals as authorization for a real project.

## Inventory feature — short workflow

The human wants a game inventory. The agent records capacity and stacking as Q-001 and Q-002 and investigates whether existing pickup code supports integration. The human confirms 20 slots and automatic stacking. Research records relevant interfaces and limitations.

Sprint 003 proposes item data, inventory logic, pickup integration and UI. Acceptance criteria cover capacity, stacking, removal and unaffected existing interactions. Persistence is excluded. The plan lists affected files, commands and risks.

The human approves revision 1. The agent records approval, implements only approved scope and records checks. If persistence becomes necessary, the agent requests revised approval rather than adding it silently.

If another agent takes over, it reads STATE.md and the sprint, validates actual work and continues from the next action. When verification is complete, the human accepts or requests rework. The agent updates roadmap and project memory.

## New project — CLI task list

A person wants a tiny local task list. This example shows initial intake, research, a failed check, in-scope rework and human acceptance.

### AGENTS.md
Use the shared [operating contract](https://walabrolu4.github.io/Autonomous-Duck-Development-Framework/templates/AGENTS.md).

### PROJECT.md

~~~~markdown
# PROJECT.md
## Purpose and users
Local CLI task list for one user.
## Scope
Add and list tasks in memory; no persistence in this sprint.
## Constraints and decisions
Use Python standard library, confirmed by illustrative human on 2026-12-09. See Q-001/R-001.
~~~~

### STATE.md

~~~~markdown
# STATE.md
## Current
- Activity: Design
- Active sprint / revision: None; 001 revision 1 accepted
- Approval: Sprint 001 approval and acceptance recorded in its file
## Roadmap
Consider persistence after human feedback.
## Handoff
Completed: add/list example. Remaining: decide persistence. Next: ask human about storage. Workspace: illustrative only, no real Git. Verification: simulated outcomes in sprint; no real execution.
~~~~

### QUESTIONS.md

~~~~markdown
# QUESTIONS.md
## Q-001
Should tasks persist? Owner Human; impact scope; blocking yes; Resolved. Human confirmed memory-only for Sprint 001.
~~~~

### RESEARCH.md

~~~~markdown
# RESEARCH.md
## R-001
Question Q-001. Illustrative inspection: Python standard library can support an in-memory list; persistence requires an additional design decision. Source to consult: https://docs.python.org/3/library/argparse.html. No live research or tests claimed.
~~~~

### sprints/001-add-list.md

~~~~markdown
# Sprint 001 — Add and list tasks
- Status: Accepted (illustrative)
- Plan revision: 1
## Objective and requirements
Add/list tasks within a single process; no persistence.
## Implementation plan
Create app.py and test_app.py; run python -m unittest. No external dependencies; risk empty input handling.
## Acceptance criteria
- [x] Added task appears in list (illustrative)
- [x] Empty input is rejected (illustrative)
## Approval history
Synthetic human: 'Approve Sprint 001 revision 1.' Example date 2026-12-09.
## Execution and verification
Simulated first check failed for empty input; corrected within scope. Simulated rerun passes both criteria. No commands actually executed; this is a documentation example.
## Human review and closure
Synthetic human: 'Accept Sprint 001.' Next: discuss persistence.
~~~~

## Existing project — dashboard

An existing dashboard has a README and code. The human wants a filter but changes direction after planning; original files and prior plan are preserved.

### AGENTS.md
Use the shared [operating contract](https://walabrolu4.github.io/Autonomous-Duck-Development-Framework/templates/AGENTS.md).

### PROJECT.md

~~~~markdown
# PROJECT.md
## Purpose and users
Existing dashboard for staff.
## Scope and constraints
Reference existing README.md and src/ as approved context; don't overwrite them during intake. Human now wants status filter instead of date filter.
## Decisions
Status filter confirmed; no new dependencies.
~~~~

### STATE.md

~~~~markdown
# STATE.md
## Current
- Activity: Design
- Active sprint / revision: 002 revision 1, Awaiting approval
- Approval: None for 002
## Roadmap
Status filter, then evaluate sorting.
## Handoff
Completed: intake; Sprint 001 cancelled. Remaining: approve 002. Next: show plan to human. Workspace/Git: illustrative only. Verification: no implementation performed.
~~~~

### QUESTIONS.md

~~~~markdown
# QUESTIONS.md
## Q-001
Which filter is needed? Owner Human; blocking yes; Resolved. Human changed request from date to status before implementation.
~~~~

### RESEARCH.md

~~~~markdown
# RESEARCH.md
## R-001
Illustrative inspection of approved src/dashboard.js indicates a status field may exist. Verify against actual code before implementation. No external source or actual inspection claimed.
~~~~

### sprints/001-date-filter.md

~~~~markdown
# Sprint 001 — Date filter
- Status: Cancelled
- Plan revision: 1
## Objective and requirements
Filter by date.
## Implementation plan
Modify src/dashboard.js; no dependencies.
## Acceptance criteria
- [ ] Date selection filters rows.
## Approval history
None.
## Execution and verification
Not started; no changes retained, no cleanup needed.
## Human review and closure
Synthetic human: 'Cancel Sprint 001; use status instead.' New Sprint 002 awaits approval.
~~~~

### sprints/002-status-filter.md

~~~~markdown
# Sprint 002 — Status filter
- Status: Awaiting approval
- Plan revision: 1
## Objective and requirements
Filter dashboard rows by status.
## Implementation plan
Modify src/dashboard.js and relevant tests; no dependencies. Verify current data shape. Exclude date filtering.
## Acceptance criteria
- [ ] Selected status shows matching rows.
- [ ] Clearing filter shows all rows.
## Approval history
Pending; no implementation authorized.
## Execution and verification
Not started.
## Human review and closure
Pending.
~~~~

## Multi-agent — search feature

Agent A plans, Agent B implements part of the approved scope, Agent C verifies after a checkpoint. The example ends at human review; actual cross-model testing is not claimed.

### AGENTS.md
Use the shared [operating contract](https://walabrolu4.github.io/Autonomous-Duck-Development-Framework/templates/AGENTS.md).

### PROJECT.md

~~~~markdown
# PROJECT.md
## Purpose and users
Search a local notes collection.
## Scope
Case-insensitive title matching; no full-text indexing. Human confirmed title-only search.
## Constraints
No new dependencies; preserve existing files.
~~~~

### STATE.md

~~~~markdown
# STATE.md
## Current
- Activity: Develop
- Active sprint / revision: 003 revision 1
- Approval: Synthetic authorization in sprint
## Roadmap
Title search; later consider content search.
## Handoff
Completed: Agent A plan, Agent B implementation, Agent C illustrative verification. Remaining: human acceptance. Next: present evidence and ask for acceptance. Relevant paths: search.py, test_search.py, sprints/003-search.md. Workspace/Git: illustrative placeholders; actual agents must verify branch/commit and working changes. Owner: Agent C; no overlapping work. Verification: synthetic pass, no real commands run.
~~~~

### QUESTIONS.md

~~~~markdown
# QUESTIONS.md
## Q-001
Title or body search? Owner Human; blocking yes; Resolved: title only.
~~~~

### RESEARCH.md

~~~~markdown
# RESEARCH.md
## R-001
Illustrative rationale: casefold-based matching avoids adding dependencies for the requested title search. Actual behavior must be tested in project context.
~~~~

### sprints/003-search.md

~~~~markdown
# Sprint 003 — Title search
- Status: Awaiting review
- Plan revision: 1
## Objective and requirements
Case-insensitive title match, no body search.
## Implementation plan
Modify search.py and test_search.py; run python -m unittest. No dependencies.
## Acceptance criteria
- [x] Case-insensitive title matches (synthetic result)
- [x] Body-only matches excluded (synthetic result)
## Approval history
Synthetic human: 'Approve Sprint 003 revision 1.' Agent A records it.
## Execution and verification
Agent B illustrative implementation, checkpointed exact remaining test action in STATE.md. Agent C illustrative verification after checking scope/workspace; synthetic tests pass. No real commands run.
## Human review and closure
Awaiting human acceptance; do not close automatically.
~~~~
