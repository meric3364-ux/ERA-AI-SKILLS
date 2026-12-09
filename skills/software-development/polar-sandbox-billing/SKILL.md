---
name: polar-sandbox-billing
description: "Test Polar checkout, subscriptions, usage billing and webhook handling in the sandbox."
---

# Polar sandbox billing

1. Map product prices, entitlements and usage meters. Use Polar sandbox credentials and URLs for test checkouts, customer portal and webhook events.
2. Verify webhook signatures before processing events. Use stable event identifiers and idempotent updates to entitlement and public-facing billing state.
3. Cover successful checkout, duplicate or reordered events, cancellation, failed payment and usage reconciliation. Compare sandbox records with application state.

Return the billing map, sandbox evidence and any launch decisions requiring approval.

[Publisher documentation and source](https://github.com/polarsource/agent-toolkit)
