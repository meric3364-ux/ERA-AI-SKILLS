---
name: graphify-code-cartographer
description: "Map a repository into a Graphify knowledge graph for architecture and dependency questions."
---

# Graphify

## Access

Use the upstream Graphify installation and a readable repository. Check the current upstream instructions before setup. If a prerequisite is unavailable, report it and complete the parts that can be verified with the available tools.

## Workflow

1. Choose the source and docs in scope. Exclude secrets, build output and vendored trees before indexing.
2. Answer dependency questions with graph paths and corresponding source files. Spot-check inferred edges against the code and report the graph revision.

[Upstream documentation](https://github.com/Graphify-Labs/graphify)
