# OpenFilm

ERA indexes [OpenFilm 0.5.2](https://github.com/openfilm/openfilm/releases/tag/v0.5.2) at commit [`8ab695b07a83`](https://github.com/openfilm/openfilm/commit/8ab695b07a836925ce950fb658fde206bcc16388). The source is [MIT-licensed](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/LICENSE). OpenFilm's name and logo are covered by the [upstream trademark policy](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/TRADEMARK.md).

## Skills and agent plugins

- Find the four [upstream skills](../CATALOG.md#upstream) with `python3 tools/search_skills.py --category upstream openfilm`. The entry point is `openfilm/openfilm`, and the supporting skills are `openfilm/film`, `openfilm/media` and `openfilm/canvas`.
- The ERA [OpenFilm production skill](../skills/cinema-production/openfilm-production/SKILL.md) combines the studio workflow with preview, export and OpenMontage handoff.
- In Claude Code, use `claude plugin install openfilm@era-ai-skills` after adding or refreshing the [ERA marketplace](UPSTREAM.md#claude-code-marketplace). ERA pins the upstream Claude Code plugin to this revision.
- In Codex, use the [publisher's marketplace](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/.agents/plugins/marketplace.json). Run `codex plugin marketplace add openfilm/openfilm` and `codex plugin add openfilm@openfilm`. The upstream [Codex manifest](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/.codex-plugin/plugin.json) defines which skills that plugin loads.
- For another compatible agent, use the [publisher's skill installer](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/README.md#installation). The publisher's installation commands follow its current release.

## Engine and Studio

The CLI uses Node.js 22.2+, FFmpeg and Chromium. It supports macOS, Windows and Linux. The first render can download Chromium. [Desktop builds](https://github.com/openfilm/openfilm/releases/tag/v0.5.2) are published for macOS and Windows. [Studio and CLI documentation](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/packages/openfilm/README.md) covers editing, preview and export. The [film specification](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/film/SPEC.md) covers `film.html` timelines and browser scenes.

```sh
npx -y openfilm@0.5.2 --version
npx -y openfilm@0.5.2 doctor
npx -y openfilm@0.5.2 open /path/to/film-project
# From the project directory
npx -y openfilm@0.5.2 look
npx -y openfilm@0.5.2 render
```

The renderer draws browser scenes by frame time and uses FFmpeg to encode video and mix sound. The upstream [examples](https://github.com/openfilm/examples) offer editable projects. The OpenFilm [plugin specification](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/README.md) and [schema](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/packages/openfilm/openfilm.schema.json) document workbenches, actions, services and extension points.

## OpenFilm MCP

The [upstream stdio server](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/packages/openfilm/src/mcp-server.mjs) exposes actions from OpenFilm's enabled plugins. Start the MCP client from the film project directory so that file actions resolve against it. Add the server in Codex with `codex mcp add openfilm -- npx -y openfilm@0.5.2 mcp`. The ERA Catalog MCP indexes the skills and their source links for discovery.

## Upstream plugins

All 29 plugin manifests in the release source are linked below. Manage OpenFilm plugins from Studio and configure media providers in **Settings → Services**. Connected services may require an account, an API key or a paid plan. The Community can supply additional workbenches and examples.

| Plugin | Role |
| --- | --- |
| [adobe](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/adobe/plugin.json) | MCP connector |
| [azure](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/azure/plugin.json) | Service |
| [brave](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/brave/plugin.json) | Service |
| [browser](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/browser/plugin.json) | Studio |
| [canva](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/canva/plugin.json) | MCP connector |
| [canvas](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/canvas/plugin.json) | Studio |
| [cartesia](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/cartesia/plugin.json) | Service |
| [cut](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/cut/plugin.json) | Studio |
| [dashscope](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/dashscope/plugin.json) | Service |
| [doubao](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/doubao/plugin.json) | Service |
| [dropbox](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/dropbox/plugin.json) | MCP connector |
| [elevenlabs](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/elevenlabs/plugin.json) | Service |
| [fal](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/fal/plugin.json) | Service |
| [film](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/film/plugin.json) | Library |
| [frameio](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/frameio/plugin.json) | MCP connector |
| [google](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/google/plugin.json) | Service |
| [groq](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/groq/plugin.json) | Service |
| [inworld](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/inworld/plugin.json) | Service |
| [keenable](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/keenable/plugin.json) | Service |
| [media](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/media/plugin.json) | Library |
| [mimo](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/mimo/plugin.json) | Service |
| [notion](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/notion/plugin.json) | MCP connector |
| [openai](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/openai/plugin.json) | Service |
| [openrouter](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/openrouter/plugin.json) | Service |
| [pexels](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/pexels/plugin.json) | Service |
| [pixabay](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/pixabay/plugin.json) | Service |
| [tavily](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/tavily/plugin.json) | Service |
| [vimeo](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/vimeo/plugin.json) | MCP connector |
| [volcengine](https://github.com/openfilm/openfilm/blob/8ab695b07a836925ce950fb658fde206bcc16388/plugins/volcengine/plugin.json) | Service |
