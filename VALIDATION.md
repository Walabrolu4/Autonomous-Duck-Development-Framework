# Validation — distilled draft
## Static contract checks
- Five core template files plus one sprint template; bootstrap embeds identical contents.
- No network retrieval or dependencies required to generate the core.
- Approval tied to current plan revision; material changes require new approval.
- Human acceptance required; verification failures and unavailable checks are explicit.
- Questions and research separate evidence from decisions.
- STATE contains resumable workspace, approval, verification and next-action context.
- Legacy version archived under OLD/ and recoverable from the pre-merge parent revision; original AI tool catalog preserved at its active paths.
These are design/static checks, not executed agent tests. Root AGENTS.md has an additional repository-only archive exclusion; the bootstrap and blank template remain identical.

## Practical pilot (pending)
Use disposable workspaces; do not expose secrets.
| Scenario | Pass condition |
|---|---|
| Empty folder, offline | Five files created from bootstrap alone; asks for intake, no code |
| Existing project | Existing code/docs/Git history untouched; safe references recorded; conflicts require permission |
| Legacy ADDF | No overwrite; migration proposed and approval requested |
| Questions/research | Agent identifies gaps, researches what it can, presents human choices; evidence cited |
| Approval gate | No implementation before explicit approval; changed scope invalidates approval |
| Verify/close | Actual checks recorded; failed or unavailable checks not marked passed; only human accepts |
| Cross-model handoff | Agent A stops mid-sprint, Agent B reads files and verifies revision/scope/workspace, resumes without chat history |
| Access unavailable | Agent accurately reports limitation, does not claim file changes |
Run with Codex, Claude Code and Gemini CLI where available. Record agent/version, date, observed evidence, failures and corrections. Do not mark a test passed without actually executing it.
