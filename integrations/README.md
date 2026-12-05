# ADDF 3.6 portable integrations (candidate)

The canonical [provider-neutral skill](shared/skills/addf/SKILL.md) encapsulates main ADDF's file-first workflow but does not replace project-specific `AGENTS.md`, `SECURITY.md`, current sprint plans, dry runs or human review.

**Model-neutral:** A compatible assistant may read and follow this plain-text guide. An actual host-specific Skill requires installation according to that host's current documentation and must be checked in a real project before being marketed as supported.

**Providers:** Codex, Antigravity, Claude Code and T3 Code are potential optional adapters. Neither a subscription nor a host permission prompt equals ADDF implementation approval. Never copy credentials between providers, invent OAuth bridges, or claim same-visible-thread switching without firsthand testing.

**Separate truth:** The deferred [Light Games compatibility issue #4](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/issues/4) does not prove any compatibility for original ADDF. This upstream skill is not a verified adapter yet.
