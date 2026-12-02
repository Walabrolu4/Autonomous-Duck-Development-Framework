# ADDF AI tool catalog

Version: 1.1  
Catalog created: 2026-12-01 (America/New_York)  
Latest successful discovery roundup imported: 2026-11-30  
Last daily research check: 2026-12-02 (America/New_York)  
Latest successful catalog discovery update: 2026-12-02  
Entries: 46
Maintained on: `ADDF_light_games` and `main`

The spreadsheet-friendly source of truth is `research/ai-tools.csv`. Open it in Excel, Numbers or Google Sheets; import as UTF-8 comma-separated data if your regional settings use a different separator. This Markdown table mirrors the same five columns for reading in GitHub and handing off between agents.

Initial entries were backfilled from the available November 18–30 task history, plus the user's already-discovered ComfyUI and Fuser. Their payment descriptions are historical summaries, not a December 1 pricing verification. Exact prices have intentionally not been copied. Baseline entries whose model is unverified say so.

`date_added` means the date a tool entered this catalog, not its launch date or original roundup date. All initial rows were added on December 1; future updates must preserve that first-added date. Multiple tags use a semicolon separator. One row represents one tool or distinct product capability, identified primarily by its canonical official URL.

After each successful daily run, append genuinely useful discoveries, update materially changed rows in place, and refresh this table from the CSV without dropping user edits. No worthwhile discoveries means no filler rows. Use the reusable procedure in `prompts/research/daily-ai-tool-discoveries.md`.

## Catalog

| Name | Tags (categories) | Date added | Link | Payment model |
|---|---|---|---|---|
| ComfyUI | image-generation; video-generation; workflow-automation | 2026-12-01 | https://www.comfy.org/ | Not reverified: user-discovered baseline; confirm local/open-source and hosted billing before use. |
| Fuser | asset-creation; workflow-automation | 2026-12-01 | https://fuser.studio/ | Not verified: user-discovered baseline; check current free access, plans and usage billing. |
| Google Stitch | ui-ux; prototyping; app-creation | 2026-12-01 | https://stitch.withgoogle.com/ | Free access subject to product quotas; connected coding-agent usage follows its own plan. |
| GitHub Agentic Workflows | workflow-automation; coding-agents; deployment | 2026-12-01 | https://github.github.com/gh-aw/ | Free tooling; model inference and GitHub Actions usage billed separately where applicable. |
| Proton Lumo Desktop | knowledge-management; workflow-automation; coding-agents | 2026-12-01 | https://lumo.proton.me/ | Freemium; paid Lumo Plus plan; confirm desktop-feature entitlement. |
| Microsoft Waza | testing; evaluation; developer-tools | 2026-12-01 | https://github.com/microsoft/waza | Free open-source tooling; model/provider usage may require separate billing. |
| Easy Lens CLI | ar-xr; game-creation; asset-creation; developer-tools | 2026-12-01 | https://easylens.snapchat.com/cli | Free tool with a Snap account; connected coding-agent usage follows its own plan. |
| OpenCode | coding-agents; developer-tools | 2026-12-01 | https://opencode.ai/ | Free open-source app; ChatGPT subscription sign-in supported; other model APIs or hosted services may cost extra. |
| Dify | workflow-automation; orchestration; integrations | 2026-12-01 | https://dify.ai/ | Free hosted Sandbox; paid cloud plans; community self-hosting; model API billing separate. |
| Audio Studio MCP | audio-music-voice; asset-creation; local-ai | 2026-12-01 | https://github.com/kanaworksai-hue/audio-studio-mcp | Free MIT code; model-weight licenses separate, including revenue conditions; local compute required. |
| Unity CLI | game-creation; coding-agents; testing; developer-tools | 2026-12-01 | https://unity.com/the-unity-cli-1.0-is-here | Free CLI; Unity Editor licensing and connected coding-agent plan remain separate. |
| TestSprite | testing; debugging; developer-tools | 2026-12-01 | https://www.testsprite.com/ | Freemium credits; paid hosted test-execution plans; connected coding-agent usage separate. |
| TK by Medium | knowledge-management; documentation; ideation-planning | 2026-12-01 | https://tk.xyz/ | Free with a Medium account at the time reported; confirm current usage limits. |
| ToolJet | app-creation; data-databases; ui-ux | 2026-12-01 | https://tooljet.com/ | Freemium cloud and paid builder plans; own-agent MCP model usage separate; some Git features require higher tiers. |
| DynoCap | developer-tools; coding-agents; local-ai | 2026-12-01 | https://github.com/baires/dynocap | Free Apache-2.0 local tool; coding-agent or model usage separate. |
| 3DGen Studio | 3d-assets; asset-creation; workflow-automation | 2026-12-01 | https://github.com/visualbruno/3DGenStudio | Free application; local compute and optional external API costs separate; model licenses vary. |
| Asta Theorizer | research; ideation-planning; knowledge-management | 2026-12-01 | https://asta.allen.ai/ | Limited free hosted access and paid usage; open-source library requires separately configured model/API access. |
| Tabstack | research; integrations; workflow-automation | 2026-12-01 | https://tabstack.ai/ | Signup credits; paid usage-credit plans; separate service billing. |
| Currents | testing; debugging; observability | 2026-12-01 | https://currents.dev/ | Time-limited trial; paid cloud plans and usage-based test-result billing; coding-agent usage separate. |
| Resurf | knowledge-management; research; documentation | 2026-12-01 | https://resurf.so/ | Time-limited trial; one-time Standard or Lifetime license; in-app AI API keys billed separately. |
| Perplexity Monitor API | research; integrations; workflow-automation | 2026-12-01 | https://docs.perplexity.ai/docs/monitors/overview | Usage-based API billing separate from consumer subscriptions. |
| Project Genie | game-creation; prototyping; asset-creation | 2026-12-01 | https://deepmind.google/models/genie/ | Eligible Google AI Ultra access at the time reported; Pro access was waitlisted; verify current availability. |
| Nod | workflow-automation; coding-agents; integrations | 2026-12-01 | https://nod.n8n.io/ | Free Apache-2.0 app; supports ChatGPT subscription sign-in; documented Gemini route uses separately billed API keys. |
| Exa Websets | research; data-databases; integrations | 2026-12-01 | https://websets.exa.ai/ | Starter credits followed by pay-as-you-go compute and search charges; separate service billing. |
| Uthana | 3d-assets; animation; asset-creation | 2026-12-01 | https://uthana.com/ | Free trial credits; paid generation usage; separate service billing. |
| Ternary Bonsai 2.5 27B | local-ai; coding-agents; developer-tools | 2026-12-01 | https://prismml.com/news/bonsai-2-5-27b | Free Apache-2.0 model; local compute required; no hosted-model subscription needed for local inference. |
| Granular | coding-agents; orchestration; developer-tools | 2026-12-01 | https://granular.build/ | Free limited tier and paid Pro plan; installed Codex can use an existing ChatGPT plan; optional hosted inference separate. |
| Polylane | deployment; observability; debugging | 2026-12-01 | https://polylane.com/ | Free limited tier and paid service plans; connected cloud resources and coding-agent usage separate. |
| Canva MCP | ui-ux; documentation; asset-creation; integrations | 2026-12-01 | https://www.canva.dev/solutions/mcp/ | Core MCP access across Canva plans with quotas; premium features require an eligible Canva plan; assistant usage separate. |
| Hurdle | testing; evaluation; developer-tools | 2026-12-01 | https://github.com/togethercomputer/hurdle | Free MIT tooling; Codex integration requires API billing; optional judge models and hosted sandboxes cost extra. |
| Koed | knowledge-management; coding-agents; local-ai | 2026-12-01 | https://github.com/koed-labs/koed | Free Apache-2.0 local tool; existing agent authentication reused; database and local-model setup required. |
| Ludo Tileset Generator | 2d-assets; game-creation; asset-creation | 2026-12-01 | https://ludo.ai/whats-new | Trial credits; paid Ludo plans; API, CLI and MCP require Pro and use credits; separate from assistant subscriptions. |
| FireVoice | audio-music-voice; asset-creation; local-ai | 2026-12-01 | https://github.com/fabwaseem/firevoice | Free MIT application and local inference; model/voice licenses separate and may restrict commercial use. |
| Rocketcrab Nova | game-creation; prototyping; app-creation | 2026-12-01 | https://rocketcrab.com/ | Free open-source platform; manual prompting can use an existing Codex or Gemini subscription. |
| Graphify | knowledge-management; documentation; developer-tools | 2026-12-01 | https://github.com/Graphify-Labs/graphify | Free open-source CLI; code analysis needs no model API; optional semantic/model backends and hosted service separate. |
| Pinky | testing; debugging; developer-tools | 2026-12-01 | https://github.com/DIYgod/pinky | Free Apache-2.0 app; MCP uses the connected agent's plan; optional Ask Pinky requires separate API credentials. |
| Prisma AI Tools | data-databases; app-creation; deployment; integrations | 2026-12-01 | https://www.prisma.io/docs/ai/tools/mcp-server | Free cloud quotas and paid plans/usage; connected assistant subscription does not cover Prisma cloud resources. |
| Editroom | video-editing; asset-creation; developer-tools | 2026-12-01 | https://github.com/robbietilton/Editroom | Free MIT editor; optional Codex uses an existing ChatGPT plan; local AI features depend on Apple hardware and OS support. |
| Taan | audio-music-voice; asset-creation; integrations | 2026-12-01 | https://taan.ai/ | Paid subscription with generation/refinement credits; MCP/API consume Taan credits separately from assistant subscriptions. |
| QA.tech | testing; debugging; integrations | 2026-12-01 | https://qa.tech/ | Limited free trial credits; paid testing service; connected Codex plan does not cover QA.tech execution. |
| Contral | coding-agents; education; testing; developer-tools | 2026-12-01 | https://contral.ai/ | Free limited tier; paid monthly/annual and lifetime offers; own-agent mode reuses Codex or Gemini CLI accounts, subject to Contral limits. |
| Miso Editor | 2d-assets; 3d-assets; animation; game-creation | 2026-12-01 | https://miso-editor.com/ | One-time purchase; optional agent features can use a ChatGPT plan; OpenAI image and Tripo 3D APIs billed separately; Steam edition is limited. |
| Anara | research; knowledge-management; documentation | 2026-12-01 | https://anara.com/ | Limited free tier and paid subscriptions/credits; Anara research, including through MCP, uses its own allowance. |
| Hexby | ui-ux; prototyping; coding-agents; app-creation | 2026-12-02 | https://hexby.ai/ | Free during beta; no bundled AI usage; existing Codex/Gemini CLI accounts and their limits apply; API-key usage is billed by the provider; future Hexby pricing not announced. |
| The Sandbox Studio | game-creation; prototyping; deployment; integrations | 2026-12-02 | https://create.sandbox.game/ | Free Studio and included hosting; bring your own AI tools/API keys and pay their provider; consumer-plan coverage for the built-in agent is unverified; creator commissions and fees apply to monetization. |
| Wisp | animation; ui-ux; asset-creation; developer-tools | 2026-12-02 | https://github.com/sushilk1991/wisp | Free MIT open-source CLI and players; no Wisp subscription or included inference; use your coding-agent subscription or separately billed model API. |

## Maintenance record

- 2026-12-01: Created version 1.0; imported 43 historical/baseline entries. This migration did not perform a new discovery search.
- 2026-12-01: Version 1.1: publish this catalog and its reusable procedure to both `ADDF_light_games` and `main`; recurring updates must be committed and pushed, with `main` changes submitted through a catalog-only pull request.

- 2026-12-02: Successful research check; added 3 tools (Hexby, The Sandbox Studio, Wisp), updated 0 existing tool rows; 46 entries total. Both destination catalogs matched before this run; all 43 original first-added dates and previous maintenance records were preserved.
  - **Hexby — established discovery with recent updates.** Official releases introduce v0.2.0 on 2026-10-19, v0.4.0 on 2026-11-27 (React Native/Expo and starting new projects), and v0.4.2 bug fixes on 2026-12-02. Its December 1 Product Hunt listing is not its original launch date. Visual editing, element annotations and before/after reviews work against actual project code. Suggested ADDF Design → Refine → Acceptance use: refine the Student Notes Summary app's mobile Notes/AI Summary tabs, review the diff and save accepted choices in project files. Documented integration: existing agent CLIs through ACP, workspace tools through MCP, Git-based review/PR handoff. Free beta; provider account limits still apply. Setup consideration: install/sign in to the agent CLI even if its editor extension already works. Downloads support Windows x64 10+ and Apple Silicon macOS 13+. Sources: https://hexby.ai/releases/ ; https://hexby.ai/pricing/ ; https://hexby.ai/docs/ai-assistant/ ; https://hexby.ai/download/ .
  - **The Sandbox Studio — newly public on 2026-12-01.** A TypeScript game studio with built-in multiplayer, hosting and browser-link publishing. Suggested ADDF Implement → Refine → Acceptance use: build a two-player cooperative beacon-hunt prototype, then collect class playtest feedback through its shared URL. Official materials document external Codex/Gemini tool support and a documentation-search MCP server; an editor-control MCP endpoint was not verified in this check. The Studio and hosting are free; AI tools/API keys use their own billing, and monetization has platform commission/fee terms. Existing consumer-plan sign-in for the built-in agent is unverified, so do not assume Codex/Gemini subscriptions cover it. Platform distribution and off-platform standalone export need evaluation before adopting it for a long-lived project. Windows/macOS creator downloads are available. Sources: https://create.sandbox.game/updates/16 ; https://www.sandbox.game/faq ; https://studio-docs.sandbox.game/ ; https://www.animocabrands.com/announcement/the-sandbox-studio-launches-enabling-creators-to-turn-concept-prototypes-into-published-monetizable-multiplayer-games .
  - **Wisp — new/recently updated open-source discovery.** Official GitHub releases date the first npm release v0.2.5 to 2026-11-30 and v0.3.0 to 2026-12-01. The latest release adds bones, two-bone inverse kinematics and rigging guidance; some landing-page limitations still describe the older build. An agent authors a readable JSON animation/state machine, validates and simulates it through CLI/MCP, and renders contact sheets for human review. Suggested ADDF Implement → Refine use: create a progress-driven study-app mascot and commit its JSON plus state-transition tests with the app. Free MIT tooling; AI usage stays with the chosen agent/provider. Node.js 20+ is required. Native iOS/Android libraries require source builds, and the newest rigs were not yet tested inside phone apps; start with the web player. Sources: https://github.com/sushilk1991/wisp/releases/tag/v0.2.5 ; https://github.com/sushilk1991/wisp/releases/tag/v0.3.0 ; https://github.com/sushilk1991/wisp/blob/main/LICENSE ; https://sushilk1991.github.io/wisp/ .
