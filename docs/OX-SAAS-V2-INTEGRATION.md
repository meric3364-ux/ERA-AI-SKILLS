# OX SaaS Builder 360 V2.0 candidate — integration contract

## Xenus connection
Existing workflow: OX_SAAS_MASTER_ORCHESTRATOR_V1 (manual only).
The hosted catalog connector exposes read operations only. The GitHub registry is the source of truth; hosted refresh requires its backend administrator.

Remote job submission contract:
- POST /v1/jobs with Authorization: Bearer <secret from n8n credential store> and JSON containing schema_version: 1, operation, name, kind.
- Operations: python-scaffold, python-react, python-docker, dotnet-scaffold.
- Example: {"schema_version":1,"operation":"python-docker","name":"ox-demo","kind":"crm"}
- Expect HTTP 202, id, pending state, proposal_sha256.
- GET /v1/jobs/{id} with same credential for status.
- No HTTP approval, arbitrary command, shell or deployment endpoint.
- An operator inspects and approves the exact proposal locally using the job manager.
- Use a dedicated test gateway on an operator-approved HTTPS address. Never disable certificate validation. No endpoint or credential is embedded here.
- Do not expose the existing Flask prototype directly to the internet. Production requires individual service identities, rate limits, authorization scope, audit retention and recovery.

## Candidate acceptance gate
1. Verify source registry and installed package.
2. Run all unit, MCP, installer, release, Docker and end-to-end tests.
3. Run Python/npm inventory and vulnerability audit and final container scan.
4. Verify hosted catalog discovery separately; a packaged skill does not imply hosted synchronization.
5. Verify real Xenus authenticated submission and status against an authorized test gateway; reject missing credentials and invalid operations.
6. Require signed artifacts, pinned dependencies/images, integrated production identity and tenant isolation before production approval.

V2.0 candidate only. No public release tag, external deployment, or live payment authorization.
