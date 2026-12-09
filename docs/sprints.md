# Sprints

A sprint is one manageable, testable increment. No fixed duration is required. Maintain a provisional roadmap in STATE.md and detail only the next useful sprint.

## Plan
Create one file using the [sprint template](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/blob/main/starter-kit/SPRINT.md). Include intended behavior, affected files, commands, dependencies, risks, exclusions, acceptance criteria and verification method.

## Approve
Present the identified plan revision to the human. A clear natural-language approval is enough when tied to that revision. Record the actual authorization and its source. No implementation before approval. Material scope changes require a revised plan and renewed approval; retain prior approvals in the sprint history.

## Execute and verify
Implement only approved scope. Record actual changes, commands, test results, evidence and deviations. If a check cannot run, mark it unverified. Never claim passing tests without evidence.

## Review and close
Request human acceptance of the result. Only the human can close a sprint as accepted. If rework materially changes scope, seek approval. Update project memory and adjust the roadmap; preserve accepted sprint history.

## Status and revisions
Draft → Awaiting approval → Approved → In progress → Awaiting review → Accepted is a typical path. Blocked and Paused are resumable states. Cancelled is a terminal state requiring a human decision. Record the reason, actual work retained, proposed cleanup and next action. Cleanup that modifies implementation requires authorization. On resume, inspect the current workspace and verify the same approved revision still applies. For material changes, preserve the prior plan or precise diff and approvals, increment the revision, and return to Design. Accepted and cancelled records are historical; create a new sprint for subsequent work.

Keep one active implementation sprint by default. If independent work is explicitly coordinated, assign nonoverlapping ownership. Sprint files may be short for small fixes. The full structure is in AGENTS.md, so no bootstrap or template download is needed after setup.
