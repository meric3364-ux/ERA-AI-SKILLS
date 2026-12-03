# Moli OS

[Moli OS](https://github.com/rudy-io/moli-os) is a Rust home automation platform with a dashboard, device integrations and an MCP server. ERA pins all 2,147 tracked upstream files at [`01f4345e91eb`](https://github.com/rudy-io/moli-os/commit/01f4345e91eb0e82c93b6453519b924c435ebd90) under `vendor/moli-os`. The source includes the [Apache-2.0 license](https://github.com/rudy-io/moli-os/blob/01f4345e91eb0e82c93b6453519b924c435ebd90/LICENSE) and [third-party notices](https://github.com/rudy-io/moli-os/blob/01f4345e91eb0e82c93b6453519b924c435ebd90/NOTICE).

From an existing ERA AI Skills checkout, fetch the pinned source with:

```sh
git submodule update --init -- vendor/moli-os
```

For a new checkout, use `git clone --recurse-submodules https://github.com/meric3364-ux/ERA-AI-SKILLS.git`.

Find the [installer skill](https://github.com/rudy-io/moli-os/blob/01f4345e91eb0e82c93b6453519b924c435ebd90/.claude/skills/installer-moli/SKILL.md) in ERA with `python3 tools/search_skills.py --category upstream moli-os`. See the publisher's [README](https://github.com/rudy-io/moli-os/blob/01f4345e91eb0e82c93b6453519b924c435ebd90/README.md) for runtime setup and MCP connection instructions.
