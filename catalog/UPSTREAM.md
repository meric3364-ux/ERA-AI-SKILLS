# Plugins and upstream skills

The links below point to the publishers’ setup instructions. In the [catalog](../CATALOG.md#upstream), each external skill points to a specific upstream commit. Catalog entries provide discovery, while installation happens in the relevant app or agent.

| Project | What ERA registers | Publisher setup |
| --- | --- | --- |
| VoiceStudio | Two published agent skills for voice production and repository maintenance. VoiceStudio also provides a local MCP integration. | [Agent setup](https://github.com/debpalash/VoiceStudio/blob/main/docs/install/agent.md) · [MCP](https://github.com/debpalash/VoiceStudio/blob/main/docs/mcp.md) |
| HyperFrames | Nine published skills for HTML video, media, templates, design and migration. ERA also has a [motion-building workflow](../skills/cinema-production/hyperframes-motion-builder/SKILL.md). | [Agent plugins](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/plugins.mdx) · [ChatGPT plugin](https://openai.com/business/plugins/hyperframes-by-heygen/) |
| Matt Pocock Skills | 27 engineering and productivity skill references. | [Plugin and skill setup](https://github.com/mattpocock/skills#installation-30-second-setup) |
| Laya | An [ERA text classification workflow](../skills/data-analytics/laya-text-classification/SKILL.md) for scoring and routing. The publisher provides a Python SDK and optional MCP server. | [SDK setup](https://github.com/NandhaKishorM/laya#installation-details) · [MCP](https://github.com/NandhaKishorM/laya#mcp-server-optional) |
| Paper Shaders | An [ERA web effects workflow](../skills/software-development/paper-shaders-web-effects/SKILL.md) for the JavaScript and React shader library. Paper Desktop offers a separate MCP integration for its design canvas. | [Shader source](https://github.com/paper-design/shaders) · [Paper Desktop MCP](https://paper.design/docs/mcp) |
| Reverse Engineer Anything | An [ERA defensive software analysis workflow](../skills/cybersecurity/defensive-software-analysis/SKILL.md) for documenting owned code using source and existing tests. | ERA workflow |
| Diagram Design | One published skill for branded, self-contained HTML and SVG diagrams. | [Plugins and standalone skill](https://github.com/cathrynlavery/diagram-design#install) |

Search with `python3 tools/search_skills.py --category upstream` or use the same category in the ERA MCP `search_skills` tool. The Matt Pocock references cover the upstream `engineering` and `productivity` collections. HyperFrames references cover the published root `skills/` collection.
