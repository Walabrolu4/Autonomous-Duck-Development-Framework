# The ADDF workflow

Understand intent → identify questions → research → design → plan the next sprint → human approval → develop → verify → human acceptance → remember.

## Three activities
- Research: investigate with authorized access, record evidence and questions; do not decide product intent or implement.
- Design: clarify requirements, record confirmed decisions, maintain the roadmap and prepare sprint plans; do not implement.
- Develop: execute only a human-approved sprint revision and verify its results.

Activities may transition in the same conversation or across agents. Announce meaningful transitions. This is a feedback loop, not a mandatory linear sequence. Not every sprint requires extensive research; known uncertainties cannot be ignored.

## Iteration and checkpoints
A discovery during development may require Research or Design before work resumes. Material scope changes require renewed approval. Factual checkpoints in STATE.md and sprint status/evidence are permitted in every activity, but changing requirements and approved plans is Design work. Memory is updated throughout the workflow. See [Sprints](sprints.md) for the two human gates and [Maintenance](maintenance.md) for security.

## Questions and research

### Surface meaningful gaps
Record questions in QUESTIONS.md with stable IDs, impact, owner, status and blocking flag. Distinguish user intent, design trade-offs, technical unknowns and feasibility.

### Research what can be answered
If the agent can investigate an unknown through approved code or sources, it should do so. Record findings in RESEARCH.md with R-IDs, source links or file paths, dates where relevant, alternatives, limitations and confidence. Cite observations rather than inventing evidence.

### Ask for decisions
Present the human with focused questions, evidence, options and a recommendation when helpful. Do not treat a recommendation as a confirmed requirement. Record the actual answer and source; update PROJECT.md or STATE.md as appropriate.

Resolve blocking questions before seeking sprint approval. Nonblocking items may remain explicitly deferred. Skip unnecessary investigations, not known uncertainties.

### Example record
Q-001 asks whether the existing API supports offline use. Its owner is Research, it blocks the offline feature, and its status is Open. R-001 records the relevant API documentation, observed limitations and confidence. If there is a product trade-off, present it to the human; record the confirmed resolution and update PROJECT.md. Evidence is not authorization.

## Design and requirements

Design converts human intent and research into confirmed project requirements and a testable next increment. Read AGENTS.md, PROJECT.md, STATE.md and relevant research and questions. Do not write implementation files.

### Establish intent
Clarify the intended users, outcomes, scope, exclusions, architecture constraints and success criteria. Preserve existing authoritative documents and reference them. Distinguish confirmed decisions from proposals and unknowns. Ask the human to resolve meaningful trade-offs; research what can be investigated independently.

### Maintain project memory
Use the responsibilities in [Project memory](project-memory.md).

### Prepare a sprint
Select the smallest useful, testable increment from the roadmap. Resolve blockers, prepare the single sprint record and present its identified revision for human approval. Detail affected paths, commands, dependencies, risks, exclusions and how acceptance will be verified. Do not implement until authorization is recorded.

### Changing intent
Return to Design when feedback changes requirements. If current approved work is affected, pause it, preserve progress and seek renewed approval or human cancellation. Do not rewrite historical accepted sprints.
