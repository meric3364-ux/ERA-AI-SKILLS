# OX administration HTTPS deployment gate

The HTTP diagnostics app is a staging component, not an internet-facing service by itself.

## Required deployment controls
- Run under the existing non-root ox-saas account.
- Bind a separate Gunicorn service to 127.0.0.1 only, on a verified free port.
- Load a distinct random token from a private mode-0600 file, never a command argument, workflow JSON or log.
- Use a trusted TLS reverse proxy or authenticated tunnel. Verify the certificate hostname and chain from the client. Never disable certificate verification.
- Restrict ingress to the three fixed GET endpoints; enforce request size, timeout and rate limits at the edge. Do not forward the existing generation API.
- Configure Authorization in an n8n credential, not a Code node or URL.
- Use a trusted administrative channel for initial secret provisioning. Do not transfer secrets over Jupyter with certificate warnings.
- No automatic approval, shell, restart, restore or software installation endpoints.
- Keep existing Cinema Factory and forced-command SSH authorization unchanged.
- No public tunnel, DNS changes, billing or installation without explicit deployment authorization.

## Acceptance
Verify local health with authenticated GET; missing or wrong tokens return 401, unsupported actions 404, POST 405, unexpected query parameters 400. Repeat through the trusted HTTPS endpoint, then run the inactive/manual Xenus workflow. Confirm no secret in logs and no external write actions.

## Rollback
Stop only the new dedicated service, remove its proxy route and revoke its token. Preserve existing gateway, database, backup files, SSH authorization and cinema services.

## Outstanding
A trusted endpoint and secure secret provisioning are not yet verified. The source registry does not establish live installation or production readiness.
