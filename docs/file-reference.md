# The five core files

## AGENTS.md
The operating contract: activities, approval, security, verification and handoffs. Read it first.

## PROJECT.md
Confirmed purpose, users, scope, requirements, architecture, constraints and durable decisions. Reference authoritative existing documents.

## STATE.md
Current progress, roadmap, risks, next action, active sprint, approval reference and handoff context. Update at meaningful checkpoints.

## QUESTIONS.md
Consequential unknowns, contradictions and assumptions. Give each a Q-ID, owner, impact, status, blocking flag and resolution.

## RESEARCH.md
Evidence, sources, options, trade-offs, recommendations and confidence. Link each investigation to relevant Q-IDs.

## sprints/
One Markdown file per actual sprint, named NNN-short-name.md. Store objective, plan, scope, acceptance criteria, approval history, execution evidence and human review together.

Existing project documents remain in their original locations. Add more files only when their size or purpose genuinely justifies them, with human agreement. Do not duplicate information across files.

## Source of truth
AGENTS.md contains the sprint structure; the generated sprint template is a convenience, not an installed dependency. Project intent belongs in PROJECT.md, evidence in RESEARCH.md, gaps in QUESTIONS.md, current progress and handoff in STATE.md, and sprint-specific approvals and evidence in the sprint record. Link between files rather than repeating entire records.
