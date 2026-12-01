---
name: nodejs-script-runner
description: "Run and verify project scripts with a compatible Node.js runtime."
---

# Node.js

## Access

Use the Node.js version declared by the project and the corresponding package manager. Check the current upstream instructions before setup. If a prerequisite is unavailable, report it and complete the parts that can be verified with the available tools.

## Workflow

1. Read the package scripts, runtime constraints and lockfile. Use the repository-selected package manager and run the intended script from its correct workspace.
2. Capture exit status and useful logs. Verify the expected output files or application behavior, and distinguish runtime setup issues from script failures.

[Upstream documentation](https://nodejs.org/docs/latest/api/)
