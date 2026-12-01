# Plugins and upstream skills

The links below point to the publishers’ setup instructions. In the [catalog](../CATALOG.md#upstream), each external skill points to a specific upstream commit. Catalog entries provide discovery, while installation happens in the relevant app or agent.

| Project | What ERA registers | Publisher setup |
| --- | --- | --- |
| Blotato ContentSkills | All 12 published skills for video production, brand planning, social writing, repurposing and scheduling. | [Source and plugin setup](https://github.com/blotato/contentskills#install) · [Blotato integrations](#blotato-integrations-and-resources) |
| VoiceStudio | Two published agent skills for voice production and repository maintenance. VoiceStudio also provides a local MCP integration. | [Agent setup](https://github.com/debpalash/VoiceStudio/blob/main/docs/install/agent.md) · [MCP](https://github.com/debpalash/VoiceStudio/blob/main/docs/mcp.md) |
| HyperFrames | Nine published skills for HTML video, media, templates, design and migration. ERA also has a [motion-building workflow](../skills/cinema-production/hyperframes-motion-builder/SKILL.md). | [Agent plugins](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/plugins.mdx) · [ChatGPT plugin](https://openai.com/business/plugins/hyperframes-by-heygen/) |
| Matt Pocock Skills | 27 engineering and productivity skill references. | [Plugin and skill setup](https://github.com/mattpocock/skills#installation-30-second-setup) |
| Laya | An [ERA text classification workflow](../skills/data-analytics/laya-text-classification/SKILL.md) for scoring and routing. The publisher provides a Python SDK and optional MCP server. | [SDK setup](https://github.com/NandhaKishorM/laya#installation-details) · [MCP](https://github.com/NandhaKishorM/laya#mcp-server-optional) |
| Paper Shaders | An [ERA web effects workflow](../skills/software-development/paper-shaders-web-effects/SKILL.md) for the JavaScript and React shader library. Paper Desktop offers a separate MCP integration for its design canvas. | [Shader source](https://github.com/paper-design/shaders) · [Paper Desktop MCP](https://paper.design/docs/mcp) |
| Reverse Engineer Anything | An [ERA defensive software analysis workflow](../skills/cybersecurity/defensive-software-analysis/SKILL.md) for documenting owned code using source and existing tests. | ERA workflow |
| Diagram Design | One published skill for branded, self-contained HTML and SVG diagrams. | [Plugins and standalone skill](https://github.com/cathrynlavery/diagram-design#install) |

Search with `python3 tools/search_skills.py --category upstream` or use the same category in the ERA MCP `search_skills` tool. The Matt Pocock references cover the upstream `engineering` and `productivity` collections. HyperFrames references cover the published root `skills/` collection.

## Blotato integrations and resources

| Resource | What it provides | Source |
| --- | --- | --- |
| ContentSkills editor and library | Local editing and rendering pipeline, dashboard, themes, effects, templates and example projects. The code is AGPL-3.0-only. Third-party assets keep their own licenses. | [Repository](https://github.com/blotato/contentskills) · [Guide](https://github.com/blotato/contentskills/blob/main/docs/GUIDE.md) · [Templates](https://github.com/blotato/contentskills/tree/main/templates) · [License](https://github.com/blotato/contentskills/blob/main/LICENSE) |
| Blotato MCP and plugin | Public MIT-licensed integration materials for Blotato's hosted publishing and analytics service. Authentication is handled through Blotato. | [GitHub](https://github.com/blotato/blotato-mcp) · [ChatGPT plugin](https://chatgpt.com/plugins/plugin_asdk_app_6ad1c468acb88191b46d69457b4f4f86) · [Codex setup](https://www.blotato.com/codex) |
| Official n8n node | Blotato actions for n8n workflows, including media upload and publishing. | [GitHub](https://github.com/Blotato-Inc/n8n-nodes-blotato) · [n8n integration](https://n8n.io/integrations/blotato/) |
| Blotato REST API | Publisher documentation for API access, including media uploads and posts. | [API guide](https://help.blotato.com/api/start) |

The [original Blotato skills marketplace](https://github.com/Blotato-Inc/blotato-skills) points to ContentSkills. All nine legacy skill names appear in the current collection.
