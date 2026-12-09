# Genjutsu for ERA AI Skills

[Upstream v4.2.1](https://github.com/AThevon/genjutsu/releases/tag/v4.2.1) is pinned to `a22540b623590505879d6489dd03d7f3072bce05`. The [upstream license](https://github.com/AThevon/genjutsu/blob/a22540b623590505879d6489dd03d7f3072bce05/LICENSE) is MIT; the [bundled UI/UX dataset and search engine](https://github.com/AThevon/genjutsu/blob/a22540b623590505879d6489dd03d7f3072bce05/skills/_jutsu/ui-ux-pro-max/UPSTREAM.md) carry their own MIT notice. The ERA marketplace tracks the complete upstream plugin at that commit, rather than copying or flattening its source.

| Component | Included or referenced | Runtime boundary |
| --- | --- | --- |
| Workflows | `cast`, `paint`, `bunshin`; all 17 internal modules and the bundle router are indexed | Modules are references, not individually supported entry points |
| Claude Code | `genjutsu@era-ai-skills`, pinned in `.claude-plugin/marketplace.json` | Installed explicitly in a Claude Code project; not enabled from ERA |
| Claude.ai / Cowork / other hosts | See [publisher installation and compatibility](https://genjutsu.athevon.dev/docs/install); select the packaging the host supports | Do not assume feature parity, especially subagent orchestration |
| Local engines and helpers | UI/UX dataset and Python search engine, Python design audit, Node orchestration and browser capture | Part of the upstream package; never started by the ERA catalog |
| Project motion libraries | CSS and Canvas, GSAP, Motion, Three.js/R3F, Jetpack Compose, Compose Multiplatform and SwiftUI | Target-project technologies, not extra ERA installations |
| Optional dependency | Impeccable for richer `bunshin` direction and review | Separate project; not bundled or installed by this integration |
| MCP | Existing ERA search/get tools surface the catalog references | Genjutsu does not supply a standalone MCP server or render service in this release |

## Discover and stage

```sh
python3 tools/search_skills.py genjutsu
python3 tools/search_skills.py --category upstream 'genjutsu cast'
# With the ERA stdio MCP dependency configured:
uv run --script tools/ox.py discover genjutsu --limit 30
uv run --script tools/ox.py select genjutsu/paint
```

For an approved Claude Code staging checkout, install `genjutsu@era-ai-skills` from the ERA marketplace using project scope. The standalone bundle and other agent installs have different packaging requirements; preserve the internal modules and review the publisher's current instructions instead of installing only the three top-level files. For `bunshin`, verify subagent and workspace permissions, Node 22+ and Chrome for capture, and agree costs and scope before use. If capture is unavailable, code-only review is not a substitute for visual acceptance.

## Production acceptance and rollback

1. Approve a preview in a disposable branch. Start with one `cast` task, not a full-site run.
2. Verify build, viewport behavior, keyboard use, reduced motion, no-JS or WebGL fallbacks where relevant, and agreed loading and animation budgets.
3. Record the host, revision, test results and any unverified claims. No unattended package installation, deployment or production writes.
4. Revert the ERA integration commit to remove catalog entries, or uninstall the plugin from the Claude Code project to stop its local availability. Reverting the catalog alone does not remove an existing host installation.
