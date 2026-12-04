---
name: era-customer-operations
description: "Use for receptionist, voice, WhatsApp, CRM, bookings, catalog lookups, quotes, handoffs, and customer follow-ups."
---

# ERA Customer Operations

## Workflow

1. Confirm channels, customer intents, approved knowledge, system of record, languages, business hours, and human handoff ownership. Define data collected and tool access per intent.
2. Map each journey from entry to outcome. Check live availability or catalog records when needed, preserve language choice and conversation context, and define deduplication keys and tool result states.
3. Draft prompts and workflows for intake, qualification, booking, quotes, and follow-ups. Distinguish a draft quote from a sent quote and a requested appointment from a confirmed calendar reservation. Escalate uncertain prices, tool errors, dispute requests, and unsupported cases.
4. Test with synthetic inputs for the happy path, duplicate delivery, ambiguous locale or time zone, failed provider, handoff, and cancellation. Pass integration and monitoring requirements to Automation Operations.

Deliver journey definitions, prompt or workflow artifacts, synthetic test results, ownership, and rollout status. Confirm that failed actions produce accurate customer-facing status.

## Reuse ERA skills

Use the ERA catalog to retrieve applicable capabilities by exact name. Apply the subset needed for this task. If an integration is unavailable, continue with the available inputs and identify the specific missing capability.

- `customer-receptionist`, `appointment-booking`, `crm-workflow`, `calendar-workflow-design`, `agent-handoff-design`, `n8n-workflow-builder`.
- Optional handoffs: `era-automation-operations`.

Read the current authorized project sources and their revisions before acting. Keep account credentials and private records in their existing systems. Treat workflow guidance as planning material and use the active tool permissions and user authorization for external actions.
