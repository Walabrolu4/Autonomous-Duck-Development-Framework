# Troubleshooting

## The agent cannot create files
Use a file-capable agent or manually copy the [starter kit](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/tree/main/starter-kit/blank). A chat-only tool should provide instructions and accurately report its limitations.

## Existing files conflict
Do not overwrite. Review a reconciliation plan and authorize only the changes you want.

## The agent wants to implement before approval
Ask it to return to Design, show the sprint plan and obtain explicit approval of the revision.

## A test cannot run
Record the missing capability or dependency and mark the criterion unverified. Do not mark the sprint accepted on the agent's authority.

## Switching models loses context
Checkpoint STATE.md and the active sprint, then tell the incoming agent to read the core files and validate the workspace and approval. If a record is missing, resolve it before proceeding.

## Documentation feels too large
Reference authoritative source documents instead of duplicating them. Split an oversized record only if useful and agreed with the human.

## The human changes direction
Pause and record work already completed. Revisit intent in Design. For a material change revise the sprint and obtain approval, or request human cancellation and create a new sprint. Never silently discard work or run rollback without approval.

## The agent is not following instructions
ADDF is a documented protocol, not a technical sandbox. Review workspace diffs, restrict tool permissions and explicitly stop work that violates the approved scope. A model may misunderstand or ignore a rule; human review remains essential.
