# Agent harnesses and developer tools

Use the [ERA agent harness evaluation workflow](../skills/ai-agents/agent-harness-evaluation/SKILL.md) to compare a baseline with a proposed configuration on routine coding, documentation or UI tasks.

| Project | Use | License | Publisher docs |
| --- | --- | --- | --- |
| Harness² | Google Research framework for evaluating and improving agent harness configuration. | Apache-2.0 | [README](https://github.com/google-research/harness2/blob/6868817518876de8fd170c6a8354daca273b6191/README.md) |
| Harness² CLI | Independent CLI fork for tuning an agent on your own tasks. | Apache-2.0 | [README](https://github.com/3ae3ae/harness2-cli/blob/a9255e719943c258ea53d072dff04b724265b834/README.md) |
| OpenCode | Terminal coding agent with multiple model providers. | MIT | [README](https://github.com/anomalyco/opencode/blob/3809c867fe88a22d8589b3d2a755f7f470db6f64/README.md) |
| Pi | Minimal coding harness with extensions, skills and prompt templates. | MIT | [README](https://github.com/earendil-works/pi/blob/800bd82733d8ef7bbface0d9dc687b9bb857af19/README.md) |
| goose | Extensible local coding agent built on Open Intelligence Kit. | Apache-2.0 | [README](https://github.com/aaif-goose/goose/blob/fa09753f35bfbfc42686c79b2f7e59268ceb9e56/README.md) |
| Pydantic AI Harness | Python framework for building configurable agent runtimes and evaluating their behavior. | MIT | [README](https://github.com/pydantic/pydantic-ai/blob/5741db0c41dc711ed4fbb0f45042ba0cc3e933b9/README.md) |
| Astryx | Customizable component library and design system for building interfaces. | MIT | [README](https://github.com/meta/astryx/blob/b1905c146273f2e70c3368f1bb88d36b3a9ecfc5/README.md) |
| T3 Code | Desktop, web and mobile interface for controlling supported coding-agent sessions. | MIT | [README](https://github.com/pingdotgg/t3code/blob/ab3a6219e5b49c46eeff06150c2193f593f559a9/README.md) |
| Agent Desktop | Accessibility-based desktop interaction for authorized application workflows. | Apache-2.0 | [README](https://github.com/vercel-labs/agent-desktop/blob/ad94639aca14f56b36f1c13504354463aa9387c8/README.md) |

The catalog indexes each project at a fixed revision. Follow the publisher's setup instructions in the intended environment. No third-party code is bundled or installed by the catalog.

## Skill collections and review

| Screenshot project | ERA entry |
| --- | --- |
| Anthropic Skills | [19 publisher skill references](../CATALOG.md#upstream) from the [pinned marketplace manifest](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/.claude-plugin/marketplace.json). Check the license in each skill folder at the pinned revision. |
| Google Elephant Goldfish Model | The [existing ERA marketplace entry](UPSTREAM.md#claude-code-marketplace) covers software specification drafting and review. |
| Cloudflare security-audit-skill | The [ERA defensive source audit](../skills/cybersecurity/defensive-source-audit/SKILL.md) covers static source review, source-based verification, structured findings and remediation. |

Astryx, T3 Code and Agent Desktop appear in the first table. The [engine index](ERA-NEXUS-ENGINES.json) holds machine-readable project metadata.

Search with `python3 tools/search_skills.py harness2`, `python3 tools/search_skills.py --category upstream anthropic-skills` or `python3 tools/search_skills.py defensive-source-audit`.
