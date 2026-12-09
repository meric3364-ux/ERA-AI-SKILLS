# Plugins and upstream skills

The links below point to the publishers’ setup instructions. In the [catalog](../CATALOG.md#upstream), each external skill points to a specific upstream commit. Catalog entries provide discovery, while installation happens in the relevant app or agent.

| Project | What ERA registers | Publisher setup |
| --- | --- | --- |
| Blotato ContentSkills | All 12 published skills for video production, brand planning, social writing, repurposing and scheduling. | [Source and plugin setup](https://github.com/blotato/contentskills#install) · [Blotato integrations](#blotato-integrations-and-resources) |
| VoiceStudio | Two published agent skills for voice production and repository maintenance. VoiceStudio also provides a local MCP integration. | [Agent setup](https://github.com/debpalash/VoiceStudio/blob/main/docs/install/agent.md) · [MCP](https://github.com/debpalash/VoiceStudio/blob/main/docs/mcp.md) |
| HyperFrames | Nine published skills for HTML video, media, templates, design and migration. ERA also has a [motion-building workflow](../skills/cinema-production/hyperframes-motion-builder/SKILL.md). | [Agent plugins](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/plugins.mdx) · [ChatGPT plugin](https://openai.com/business/plugins/hyperframes-by-heygen/) |
| OpenFilm | Four upstream agent skills, the Studio plugin inventory, a rendering engine entry and an ERA production workflow. | [OpenFilm installation and inventory](OPENFILM.md) |
| Moli OS | Full Rust home automation source and the publisher’s installer skill, pinned to one revision. | [Source, installer and MCP](MOLI-OS.md) |
| Matt Pocock Skills | 27 engineering and productivity skill references. | [Plugin and skill setup](https://github.com/mattpocock/skills#installation-30-second-setup) |
| Laya | An [ERA text classification workflow](../skills/data-analytics/laya-text-classification/SKILL.md) for scoring and routing. The publisher provides a Python SDK and optional MCP server. | [SDK setup](https://github.com/NandhaKishorM/laya#installation-details) · [MCP](https://github.com/NandhaKishorM/laya#mcp-server-optional) |
| Paper Shaders | An [ERA web effects workflow](../skills/software-development/paper-shaders-web-effects/SKILL.md) for the JavaScript and React shader library. Paper Desktop offers a separate MCP integration for its design canvas. | [Shader source](https://github.com/paper-design/shaders) · [Paper Desktop MCP](https://paper.design/docs/mcp) |
| Reverse Engineer Anything | An [ERA defensive software analysis workflow](../skills/cybersecurity/defensive-software-analysis/SKILL.md) for documenting owned code using source and existing tests. | ERA workflow |
| Diagram Design | One published skill for branded, self-contained HTML and SVG diagrams. | [Plugins and standalone skill](https://github.com/cathrynlavery/diagram-design#install) |
| Screenshot toolkit | Fifteen projects, Git and Git LFS, plus pinned upstream skill inventories for Game Studios, Paid Ads, and Vibe Trading. | [Project inventory](../skills/software-development/era-screenshot-toolkit/references/projects.md) · [Git reference](../skills/software-development/era-screenshot-toolkit/references/git.md) |

Search with `python3 tools/search_skills.py --category upstream` or use the same category in the ERA MCP `search_skills` tool. The Matt Pocock references cover the upstream `engineering` and `productivity` collections. HyperFrames references cover the published root `skills/` collection.

## Open-source developer tools

These eight projects are indexed in the [engine registry](ERA-NEXUS-ENGINES.json). The linked ERA skills are instruction drafts. Each upstream project has its own requirements and installation process.

| Project | Upstream license | ERA workflow | Publisher source and setup |
| --- | --- | --- | --- |
| Appwrite | BSD-3-Clause | [Backend integration](../skills/software-development/appwrite-backend-integration/SKILL.md) | [Appwrite](https://github.com/appwrite/appwrite) · [Official MCP server](https://github.com/appwrite/mcp) (MIT, scoped OAuth for the hosted service) |
| PocketBase | MIT | [Prototype backend](../skills/software-development/pocketbase-prototype-backend/SKILL.md) | [Current upstream](https://ganigeorgiev.com/pocketbase/pocketbase) · [Archived GitHub repository](https://github.com/pocketbase/pocketbase) |
| Openship | Apache-2.0 | [Staging deployment](../skills/software-development/openship-staging-deployment/SKILL.md) | [Self-hosted deployment platform](https://github.com/oblien/openship) |
| DeepDiagram | AGPL-3.0 | [Editable diagrams](../skills/software-development/deepdiagram-editable-diagrams/SKILL.md) | [Diagram platform and model configuration](https://github.com/LingyiChen-AI/DeepDiagram) |
| Screenize | Apache-2.0 | [macOS demos](../skills/cinema-production/screenize-macos-demos/SKILL.md) | [macOS recorder](https://github.com/syi0808/screenize), development paused |
| Polar | Apache-2.0 | [Sandbox billing](../skills/software-development/polar-sandbox-billing/SKILL.md) | [Billing platform](https://github.com/polarsource/polar) · [Agent toolkit](https://github.com/polarsource/agent-toolkit) (MIT) · [Sandbox and live MCP setup](https://polar.sh/docs/integrate/mcp) |
| SSGOI | MIT | [Page transitions](../skills/software-development/ssgoi-page-transitions/SKILL.md) | [Library docs](https://ssgoi.dev) · [Agent plugin and skill source](https://github.com/meursyphus/ssgoi/tree/0dcbf82eeaa55580d2f1514d54bf127059e8be42/plugins/ssgoi) |
| Samasante Liquid Glass | MIT | [React refraction effects](../skills/software-development/samasante-liquid-glass-effects/SKILL.md) | [React library source](https://github.com/samasante/liquid-glass) · [Demo and setup](https://glass.samasante.com) |

[Slothy](https://play.google.com/store/apps/details?id=com.dotsystems.slothy) is listed as a mobile app and its publisher's open-source repository could not be verified. [Iconly](https://iconly.pro) distributes icon assets under its own terms. Both are recorded here as references only.

## Claude Code marketplace

Add the ERA marketplace in Claude Code or from your terminal. Install the plugin IDs you want from the table below.

```sh
claude plugin marketplace add https://github.com/meric3364-ux/ERA-AI-SKILLS.git
claude plugin install planning-with-files@era-ai-skills
claude plugin list
```

Each marketplace entry points to a specific upstream commit. After a new ERA release, run `claude plugin marketplace update era-ai-skills` followed by `claude plugin update <id>@era-ai-skills` for the plugins you use. Review the publisher's setup for runtime dependencies and service configuration. Claude Mem and Memsearch retain session context. Fast Jev Compaction uses a TypeSafe API key and sends session context to that service. Claude Octopus can use separately configured model providers.

| Project | ERA plugin ID | Purpose |
| --- | --- | --- |
| [agent-reach](https://github.com/Panniantong/Agent-Reach) | Publisher setup | Standalone tools for retrieving public web content through supported sources. |
| [agents](https://github.com/wshobson/agents) | `accessibility-compliance`, `documentation-standards`, `unit-testing` | Claude Code Workflows, a collection of engineering plugins and agents. |
| [autoharness](https://github.com/tigerless-labs/autoharness) | `autoharness` | Extract reusable skills from agent work and feedback. |
| [career-ops](https://github.com/career-ops-hq/career-ops) | `career-ops` | Research roles and prepare CVs, cover letters and interview materials. |
| [cc-safety-net](https://github.com/kenryu42/cc-safety-net) | `cc-safety-net` | Block destructive commands and protect secrets through a pre-execution hook. |
| [claude-mem](https://github.com/thedotmack/claude-mem#installation) | Publisher setup | Capture and retrieve useful Claude Code session context across sessions. |
| [claude-octopus](https://github.com/nyldn/claude-octopus) | `octo` | Compare research, designs and code using multiple model providers. |
| [claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | `frontend-design`, `plugin-dev` | Anthropic's plugin collection. Its own marketplace lists the complete set. |
| [claude-skills](https://github.com/alirezarezvani/claude-skills) | `product-skills` | Product, marketing and operational skill collections. |
| [claus](https://github.com/clrgit/claude-claus) | Publisher setup | Likely match for the captured Claus entry. Runs and monitors Claude Code sessions in a browser. |
| [compound-engineering](https://github.com/EveryInc/compound-engineering-plugin) | `compound-engineering` | Plan, review and capture reusable engineering decisions. |
| [design-extract](https://github.com/Manavarya09/design-extract) | `designlang` | Extract design tokens and audit accessibility on sites you are authorized to analyze. |
| [elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | `egm` | Draft and independently review software specifications. |
| [fast-jev-compaction](https://github.com/tamaratran/fast-jev-compaction) | `fast-jev-compaction` | Use TypeSafe Jev to compact Claude Code session context. |
| [floorplan](https://github.com/haydenschmitty/floorplan) | `floorplan` | Create an interactive architecture map for a codebase. |
| [harness](https://github.com/revfactory/harness) | `harness` | Design specialized agent teams and their skills. |
| [i-have-adhd](https://github.com/ayghri/i-have-adhd) | `i-have-adhd` | Make coding-assistant responses easier to scan and act on. |
| [marketingskills](https://github.com/coreyhaines31/marketingskills) | `marketing-skills` | Apply marketing workflows for copy, SEO, analytics and conversion. |
| [memsearch](https://github.com/zilliztech/memsearch) | `memsearch` | Store and retrieve session context using Markdown and a vector-backed memory index. |
| [OpenFilm](https://github.com/openfilm/openfilm) | `openfilm` | Author and render films as web pages. [Setup and runtime](OPENFILM.md). |
| [pixelfx](https://github.com/patch-gg/pixelfx) | `pixelfx` | Create and adapt pixel-art effects for games and web projects. |
| [planning-with-files](https://github.com/OthmanAdi/planning-with-files) | `planning-with-files` | Keep plans, findings and progress in project files across sessions. |
| [Polar Agent Toolkit](https://github.com/polarsource/agent-toolkit) | `polar` | Billing setup, integration, testing, configuration and migration. Authenticate to the sandbox for test work. |
| [ponytail](https://github.com/DietrichGebert/ponytail) | `ponytail` | Guide coding agents toward simpler implementations and less unnecessary code. |
| [SSGOI](https://github.com/meursyphus/ssgoi) | `ssgoi` | Mobile web routing, layouts and page transitions. |
| [universal-modder](https://github.com/rehan-remade/universal-modder) | `universal-modder` | Build assets, mods and showcases for owned games in supported modding environments. |
| [unslop](https://github.com/heydamir/unslop) | `unslop` | Review and refine web interface design. |
| [vibe-wise](https://github.com/nykooi1/vibe-wise) | `vibe-wise` | Learn how a codebase works while the agent makes changes. |

Anthropic, Agents and Claude Skills maintain larger marketplaces. ERA provides the plugins listed above and indexes the publishers' marketplace manifests for their remaining entries. Agent Reach and Claus use standalone installations. Claude Code reserves the `claude-mem` name for new third-party marketplace entries, so use the publisher's installation instructions for Claude Mem.

## Blotato integrations and resources

| Resource | What it provides | Source |
| --- | --- | --- |
| ContentSkills editor and library | Local editing and rendering pipeline, dashboard, themes, effects, templates and example projects. The code is AGPL-3.0-only. Third-party assets keep their own licenses. | [Repository](https://github.com/blotato/contentskills) · [Guide](https://github.com/blotato/contentskills/blob/main/docs/GUIDE.md) · [Templates](https://github.com/blotato/contentskills/tree/main/templates) · [License](https://github.com/blotato/contentskills/blob/main/LICENSE) |
| Blotato MCP and plugin | Public MIT-licensed integration materials for Blotato's hosted publishing and analytics service. Authentication is handled through Blotato. | [GitHub](https://github.com/blotato/blotato-mcp) · [ChatGPT plugin](https://chatgpt.com/plugins/plugin_asdk_app_6ad1c468acb88191b46d69457b4f4f86) · [Codex setup](https://www.blotato.com/codex) |
| Official n8n node | Blotato actions for n8n workflows, including media upload and publishing. | [GitHub](https://github.com/Blotato-Inc/n8n-nodes-blotato) · [n8n integration](https://n8n.io/integrations/blotato/) |
| Blotato REST API | Publisher documentation for API access, including media uploads and posts. | [API guide](https://help.blotato.com/api/start) |

The [original Blotato skills marketplace](https://github.com/Blotato-Inc/blotato-skills) points to ContentSkills. All nine legacy skill names appear in the current collection.
