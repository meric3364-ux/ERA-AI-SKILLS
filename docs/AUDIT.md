# ERA component audit

Inventory inspected at baseline commit `e6d9b0ac3cb44431c2b88f2242c35560fdcea4bd`.

| Component | Inventory and execution status |
| --- | --- |
| Registry | 546 local instruction drafts. Structural validation covers metadata and paths. Three instruction files are reviewed and pinned for execution through OX. Provider integrations and domain correctness require separate verification. |
| Generated catalog | 500,000 Phase 9 entries include 499,500 generated drafts and 500 starter skills. Bulk archives and the scale tools remain available separately. |
| External skills | 331 ECC references and 291 references across 35 upstream collections. Published commit pins identify sources for manual review. |
| Claude Code plugins | 26 marketplace entries, each pinned to a source commit. Plugin hooks, dependencies, licenses and permissions remain publisher-specific. |
| ERA MCP | Local Python stdio server and hosted Streamable HTTP endpoint expose read-only catalog tools. |
| OpenFilm | OpenFilm 0.5.2 is pinned in the upstream index. Studio, rendering engine, 29 OpenFilm plugin manifests and upstream MCP are documented. Publisher prerequisites include Node.js 22.2+, FFmpeg and Chromium. The pinned source declares MIT plus separate trademark terms. |
| Moli OS | Optional Rust engine, device integrations and MCP at gitlink `01f4345e91eb0e82c93b6453519b924c435ebd90`. Publisher source includes Apache-2.0 and third-party notices. |
| ERA Nexus | 143 indexed engine entries carry discovery or repository-verification status. A separate Nexus index lists 104 instruction drafts. Review source, license and dependency tree before enabling any candidate. |
| Codex | Integrated through the publisher CLI. Apache-2.0 applies to upstream Codex source. Account and hosted service access have separate terms. Compatibility checks verify CLI options and shell feature support. `doctor` checks login separately. |

The runtime install ships tracked ERA files via Git and needs no pip, npm, submodule initialization or package-manager access. The selected Codex binary is supplied separately by the user and comes from PATH. Pin the publisher release and verify its artifact through the publisher's channel. Linux CLI compatibility was checked with `codex-cli 0.172.0-alpha.2`.

The existing optional stdio MCP script pins `mcp==1.29.0` and requires Python 3.10+. Its transitive resolution is independent of the runtime and includes HTTP, validation, authentication and platform-specific packages. Review and lock the resolved set for your target platform before installing it. Existing upstream plugin, engine and optional MCP installation instructions are independent of OX. No external plugin or engine was installed in this work.

For a new dependency, record publisher, exact version or commit, platform requirements, licenses and notices across its dependency graph, and artifact hashes where available. Review install scripts, hooks, MCP capabilities and requested account access. Check advisories against the resulting locked versions before installation.

Validation checks upstream revision pins, OX instruction digests, tracked symlinks and common credential formats. Reports include filenames without matching credential values. Runtime CI uses mock Codex tests without account credentials. Live provider behavior requires a separate authenticated smoke test.
