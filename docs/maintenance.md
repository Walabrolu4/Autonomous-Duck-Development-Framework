# Project evolution and maintenance

ADDF uses the same small sprint loop for new features, bug fixes, architecture changes and maintenance.

## New requirements
Revisit intent, questions and evidence. Record confirmed changes in PROJECT.md and adjust the provisional roadmap in STATE.md. If the active sprint is affected, pause or revise it and seek approval. Do not edit accepted sprint history to make it appear that requirements never changed.

## Bugs and urgent fixes
Create a suitably small sprint: observed behavior, expected behavior, affected paths, fix, regression check and approval. Urgency may shorten the plan but does not remove human authorization or verification.

## Architecture changes
Research alternatives and migration risks, record the human decision, and plan a testable increment with rollback as appropriate. Obtain approval before changing implementation or dependencies.

## Long breaks
Inspect the workspace, relevant external dependencies, requirements, open questions and actual verification evidence. Check whether the recorded plan and approval still apply. Resume only if they do; otherwise revise the plan.

## Growing projects
Keep the five core files and one file per sprint. Refer to existing architecture documents or split oversized records only when useful and agreed with the human. No extra release hierarchy or mandatory trackers are required.
