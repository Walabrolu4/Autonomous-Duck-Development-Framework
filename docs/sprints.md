# Sprints

A sprint is one manageable, testable increment. No fixed duration is required. Maintain a provisional roadmap in STATE.md and detail only the next useful sprint.

## Plan
Conversational Explore needs no sprint. If exploration requires code, plan that experiment in Design and obtain ordinary sprint revision approval before Develop. Create one file using the [sprint template](https://walabrolu4.github.io/Autonomous-Duck-Development-Framework/templates/SPRINT.md). Include intended behavior, affected files, commands, dependencies, risks, exclusions, acceptance criteria and verification method.

## Human approval
Show the sprint ID and identified plan revision with scope, risks and acceptance criteria. Ask the human for explicit approval. Natural language is enough when unambiguous: for example, "Approve Sprint 003 revision 2." Record the actual message and its source/date in Approval history. Silence, an agent assertion, or an approval for another revision is not authorization.

No implementation before approval. A material change to behavior, affected scope, dependencies, risk or acceptance criteria requires a new revision and renewed approval. Retain the prior plan or precise diff and approval history. Pause affected work while deciding; preserve unrelated work.

## Development and verification
Develop is authorized execution, not independent product decision-making.

### Before changing files
Read the opening files and active sprint. Verify its specific revision was approved by the human, the workspace matches the recorded state and your tools are authorized. Check for unrelated work and conflicts. If approval is unclear, return to Design.

### During execution
Modify only approved paths and behavior. Run approved commands. Record actual changes and test evidence in the sprint. If a blocker or material scope change emerges, stop affected work, checkpoint and return to Explore, Research or Design as appropriate. Preserve the approved plan and approval history; brainstorming is not a scope change or new authorization. Do not install unapproved dependencies, publish or reset existing changes.

### Verification
Use the acceptance criteria to guide actual tests and inspection. Record commands, observed results, evidence paths and failures. Distinguish passed, failed and unverified checks. A failed check is not completion; rework inside the approved scope may continue, while material changes require renewed approval.

## Human acceptance and closure
After verification, present actual evidence, failures and unverified checks. Ask the human to accept the sprint or request rework. Acceptance is a separate human action, not inferred from implementation approval. Cancellation is also a human decision; cleanup requires appropriate approval. Update project memory and roadmap; preserve accepted sprint history.

## Status and revisions
Draft → Awaiting approval → Approved → In progress → Awaiting review → Accepted is a typical path. Blocked and Paused are resumable states. Cancelled is a terminal state requiring a human decision. Record the reason, actual work retained, proposed cleanup and next action. Cleanup that modifies implementation requires authorization. On resume, inspect the current workspace and verify the same approved revision still applies. For material changes, preserve the prior plan or precise diff and approvals, increment the revision, and return to Design. Accepted and cancelled records are historical; create a new sprint for subsequent work.

Keep one active implementation sprint by default. If independent work is explicitly coordinated, assign nonoverlapping ownership. Sprint files may be short for small fixes. The full structure is in AGENTS.md, so no bootstrap or template download is needed after setup.

## Tool permissions
Sprint approval does not override platform security or grant access to unapproved files, secrets, external uploads, destructive actions or publishing. ADDF is a behavioral contract, not an enforcement engine.
