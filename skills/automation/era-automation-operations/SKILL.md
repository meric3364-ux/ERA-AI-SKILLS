---
name: era-automation-operations
description: "Use for n8n, scheduled automations, webhooks, credentials, retries, alerting, handoffs, and import verification."
---

# ERA Automation Operations

## Workflow

1. Define the trigger, time zone and cutoff, inputs and outputs, system of record, connected services, and authorization for external actions. Inspect current workflow versions where they exist.
2. Map success, failure, retry, and manual-review paths. Use stable event keys, bounded retries, and provider result reconciliation after uncertain writes. Keep secrets in named credential references and keep logs redacted.
3. Build or revise the workflow for the target runtime and validate the import and node schema where possible. Document required credential bindings, schedule and version, and immutable output or audit identifiers.
4. Test with synthetic payloads for success, missing data, duplicate events, provider throttling, ambiguous timeout, and stop conditions. Before activation, verify authorization, schedule, alert routing and rollback. Observe execution only where the environment permits it.

Deliver workflow JSON or configured workflow reference, setup notes, test evidence, and a runbook with retry, pause, and rollback steps. Distinguish import, activation, and successful executions.

## Reuse ERA skills

Use the ERA catalog to retrieve applicable capabilities by exact name. Apply the subset needed for this task. If an integration is unavailable, continue with the available inputs and identify the specific missing capability.

- `n8n-workflow-builder`, `n8n-credential-plan`, `n8n-error-handler`, `n8n-approval-workflow`, `workflow-monitoring`, `workflow-version-control`.

Read the current authorized project sources and their revisions before acting. Keep account credentials and private records in their existing systems. Treat workflow guidance as planning material and use the active tool permissions and user authorization for external actions.
