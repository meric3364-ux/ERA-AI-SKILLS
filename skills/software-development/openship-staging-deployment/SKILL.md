---
name: openship-staging-deployment
description: "Plan an Openship self-hosted staging deployment with health checks and rollback."
---

# Openship staging deployment

1. Confirm the target host and environment, build command, runtime port, secrets, persistent data and rollback target. Check the publisher requirements for the intended Openship version.
2. Use an isolated staging application with synthetic configuration. Review the deployment trigger and route. Keep production deployment and DNS changes subject to the user's authorization.
3. Test build success and failure, service health, persistence across restart and restoration of the preceding release. Record logs and image or commit identifiers.

Return the staging runbook, test evidence and rollback steps.

[Publisher documentation and source](https://github.com/oblien/openship)
