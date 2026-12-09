# Human authorization and acceptance

The human owns product intent, confirmed trade-offs, implementation authorization and acceptance. The agent may investigate, propose and document, but cannot authorize itself.

## Approval
Show the sprint ID and identified plan revision with scope, risks and acceptance criteria. Ask the human for explicit approval. Natural language is enough when unambiguous: for example, "Approve Sprint 003 revision 2." Record the actual message and its source/date in Approval history. Silence, an agent assertion, or an approval for another revision is not authorization.

## Changes
A material change to behavior, affected scope, dependencies, risk or acceptance criteria requires a new revision and renewed approval. Retain the prior plan or precise diff and approval history. Pause affected work while deciding; preserve unrelated work.

## Acceptance
After verification, present actual evidence, failures and unverified checks. Ask the human to accept the sprint or request rework. Acceptance is a separate human action, not inferred from implementation approval. Cancellation is also a human decision; cleanup requires appropriate approval.

## Tool permissions
Sprint approval does not override platform security or grant access to unapproved files, secrets, external uploads, destructive actions or publishing. ADDF is a behavioral contract, not an enforcement engine.
