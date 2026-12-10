# Getting started

## One file is enough
1. [Download ADDF_BOOTSTRAP.md](https://raw.githubusercontent.com/Walabrolu4/Autonomous-Duck-Development-Framework/main/ADDF_BOOTSTRAP.md).
2. Open a file-capable AI agent in your project folder and provide the file.
3. Say **"Follow this file."**
4. Supply existing documents or code paths you authorize, a defined goal, or simply an idea you want to explore. Identify sensitive files that must not be read.
5. Collaborate on direction if needed; review the proposed first sprint only when enough is known.

The agent creates five core Markdown files, preserves existing work and asks for approval before implementing anything. Setup itself needs no network access. Research or your chosen agent may require connectivity.

## Starting with just an idea
Tell the agent what you are considering, even if it is as vague as "I want to make a game." In Explore, the agent should offer useful possibilities, ask focused questions and record tentative options without writing code or forcing a sprint. You can choose a direction, investigate an uncertainty in Research, defer the idea or continue exploring. When intent is clear, Design establishes confirmed requirements and plans the next useful increment. If your goal is already defined, skip Explore when unnecessary.

## Existing projects
Use the same bootstrap. The agent checks for conflicts, preserves originals and references approved existing documents rather than duplicating them. It must ask before replacing any file. Git is optional; preserve existing history.

## Manual setup
Download the five files generated from the bootstrap at [individual templates](https://walabrolu4.github.io/Autonomous-Duck-Development-Framework/templates/) into a conflict-free project root. Use the [sprint template](https://walabrolu4.github.io/Autonomous-Duck-Development-Framework/templates/SPRINT.md) for each real sprint. Read AGENTS.md, PROJECT.md and STATE.md, then begin intake. A chat-only agent can provide templates and instructions but cannot claim to have created local files.

## What happens next
The agent enters Explore, Research or Design according to your starting point, clarifies intent, researches meaningful unknowns, and presents a sprint for human approval when ready. You do not need to memorize commands or manually switch modes.

## Resume an initialized project
Open the actual project workspace, then ask the agent to read AGENTS.md, PROJECT.md and STATE.md and resume. Some agents automatically discover AGENTS.md; others need to be told explicitly. Use the same files regardless of model. Do not rerun the bootstrap or overwrite project memory. For incomplete setup, agree on a reconciliation plan before making conflicting changes. If setup cannot finish, report the blocker instead of claiming readiness.
