---
name: vercel-deployment
description: "Deploy a Vercel preview, verify the site and prepare an authorized production launch or rollback."
---

# Vercel

## Access

Use the Vercel CLI or connected account with access to the intended project. Check the current upstream instructions before setup. If a prerequisite is unavailable, report it and complete the parts that can be verified with the available tools.

## Workflow

1. Resolve the intended account, project, framework and deployment target. Check required environment variable names and the build output for that target.
2. Open the preview and test critical routes, assets and server actions. When requested, promote the verified deployment and check the production URL. Record the rollback deployment reference.

[Upstream documentation](https://vercel.com/docs/cli)
