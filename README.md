# ADDF — Distilled

**One file to start. Five files to remember. One file per sprint.**

Autonomous Duck Deployment Framework is a model-agnostic, file-first protocol for human-directed AI development. Distilled Core 1.0 is the active framework on main. It remains a draft pending practical agent validation; no stable release has been published.

## Start here
Download [ADDF_BOOTSTRAP.md](ADDF_BOOTSTRAP.md), open a file-capable agent in your project and say **"Follow this file."** The file contains the whole core and templates, including onboarding for new and existing projects. No external starter kit, network retrieval, API keys or CLI installer are required. The agent needs authorized workspace access; chat-only tools can provide files and instructions instead.

Alternatively copy the five files from [starter-kit/blank/](starter-kit/blank/) into a conflict-free project root and use [the sprint template](starter-kit/SPRINT.md) when planning actual work. Do not copy this framework repository's own project memory into your project.

## The core
| File | Responsibility |
|---|---|
| AGENTS.md | Agent operating contract, security, approval and handoff rules |
| PROJECT.md | Confirmed intent, requirements, architecture and durable decisions |
| STATE.md | Current progress, flexible roadmap, risks, next action and handoff |
| QUESTIONS.md | Gaps, blockers and human decisions |
| RESEARCH.md | Evidence, alternatives and recommendations |
| sprints/NNN-short-name.md | One record per sprint: plan, authorization, execution, verification and human review |

Read AGENTS.md first. Understand → question/research → design → plan a sprint → human approval → develop → verify → human acceptance → remember. Switch activities in one session or across different models. Plan only the next sprint in detail; adapt the roadmap as you learn. The human owns intent, scope authorization and acceptance; the agent owns execution and honest records. Small tasks need small plans, not fewer safeguards.

## Moving from ADDF 3.5
The previous framework is preserved in [OLD/](OLD/) and at [the original revision](https://github.com/Walabrolu4/Autonomous-Duck-Development-Framework/tree/6e73d11e0876519b4c66dce51d6e1cad63015bea). Migration is opt-in: merge DOMAIN, relevant decisions and conventions into PROJECT; state, risks and roadmap into STATE; preserve questions and summarize research with references; combine each sprint's artifacts into a single record without changing approval or verification history. Consolidate security and workflow rules into AGENTS. Retain originals until the operator approves the migration. Do not automatically replace an existing project brain. The entire previous repository snapshot lives in OLD/ for reference only. Its website, documentation, workflows, agent instructions and starter kits are not active. Do not include OLD/ when installing ADDF.

The repository's AI tool catalog remains available as optional research: [CSV](research/ai-tools.csv) and [Markdown](research/ai-tools.md). It is not installed in adopting projects.

## Validation
See [VALIDATION.md](VALIDATION.md) for the static checks and practical pilot checklist. This is a draft until tested in real agent environments.

License: [CC BY 4.0](LICENSE).
