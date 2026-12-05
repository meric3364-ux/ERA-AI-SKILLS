---
name: defensive-source-audit
description: "Review maintained source code for security defects, verify findings from code, and produce structured remediation records. Use for defensive source review or a request to adapt the Cloudflare security-audit workflow for code maintenance."
---

# Defensive source audit

Review only source, configuration, dependency manifests and existing test results supplied for an authorized project. Use static evidence and ordinary expected-behavior checks. Keep access read-only during the review.

1. Record the source revision, relevant entry points, trust boundaries and coverage gaps. Inspect input validation, authorization, secret handling and data exposure.
2. For each finding, trace the applicable code path and record which control is missing or ineffective. Cross-check the claim in a separate source pass and discard duplicates. Mark unresolved claims as requiring review.
3. Return a JSON array with one record per finding. Include `id`, `severity`, `confidence`, `path`, `line`, `source_evidence`, `impact`, `recommended_fix` and `verification_status`. Redact sensitive values and state any assumptions.
4. If remediation is requested, make the smallest source change that restores the intended control and check it with existing tests or ordinary positive and negative cases. Report the checks actually run and the remaining gaps.

Keep the deliverable focused on code evidence, corrections and expected security behavior. Exclude exploit development, attack reproduction and automated offensive workflows.
