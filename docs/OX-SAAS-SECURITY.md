# OX SaaS security and release gate

Status: local prototype, not production approved.

## Verified controls and limits
- Gateway operation allowlist, validated names, exclusive project creation, request and output integrity.
- Submission token and local OS-based approval boundary; no remote approval endpoint.
- SQLite queue claim transaction; interrupted running jobs need operator recovery.
- PostgreSQL RLS uses trusted application-supplied tenant context; a compromised runtime SQL client can change its custom GUC. Not a boundary against such a client.
- Local Flask/React and .NET demos have no integrated production identity or tenant isolation.
- Synthetic billing does not process payments.
- MCP discovery and preview only. Hosted search is not synchronized.
- Installer validates registered Git blobs; extra inputs rely on trusted checkout. SHA-256 manifests are unsigned and cannot establish publisher authenticity.

## Release requirements still open
- Pin and audit Python, npm, .NET dependencies and container base image digests; generate an SBOM.
- Enforce TLS, individual service identities, authorization scopes, secret rotation, request throttling and audit log retention before remote exposure.
- Integrate production identity, server-derived tenancy, database migrations and provider sandbox billing; test negative cases.
- Add interrupted-job recovery, disk quotas, monitoring, backup and restore drills.
- Independently review source, supply chain, dependency licenses and threats; sign release artifacts and distribute trusted verification keys.
- Require explicit operator authorization for production activation and external expenditure.

## Local source package
From a trusted checkout, use Python 3.12:
`python tools/ox_saas_release.py build --destination /existing/local/directory --version 1.0.0`
Verify with `python tools/ox_saas_release.py verify --archive PATH --sha256 TRUSTED_DIGEST`.
A digest supplied by the same untrusted source as the ZIP is not authentication.
Do not extract untrusted archives. Use isolated environments and review dependencies before installation.
