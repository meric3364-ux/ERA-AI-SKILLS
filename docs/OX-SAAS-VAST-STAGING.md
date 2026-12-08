# Vast.ai staging handoff

## Verified infrastructure evidence
Xenus manual execution 473 returned system_health OK through the forced-command dispatcher V1.6: 32 reported CPU cores, 94079 MiB total RAM, 67156 MiB available RAM, 569344 MiB workspace storage and 298995 MiB free. Execution 472 verified ERA Cinema API and ComfyUI health. These are point-in-time diagnostics, not resource reservations.

## Authorization boundary
The existing cinema SSH credential is read-only. Do not change its forced command, grant sudo, reuse its private key for a broader account, or modify the cinema services. A server administrator must perform the separate installation. No new instance, GPU workload, external listener or paid service is required for the initial test.

## Local staging installation
Run only in an authorized non-root administrative session with write permission to an isolated persistent directory. Review the pinned Git revision and dependency policy before executing. These instructions do not constitute a production deployment.

```sh
set -eu
umask 077
test "$(id -u)" -ne 0
mkdir -p "$HOME/ox-saas-staging"
cd "$HOME/ox-saas-staging"
test ! -e source
git clone --no-checkout https://github.com/meric3364-ux/ERA-AI-SKILLS.git source
git -C source checkout --detach 5f01659e7111d264bde22a44005c6fe6cb687214
python3.12 -m venv venv
# Review and install platform-appropriate audited dependencies separately.
# The previously tested Ubuntu Python wheel archive is platform-specific.
# For the TLS fixture, Flask and its transitive dependencies are required.
mkdir -p state
chmod 700 state
```

After reviewed dependencies are installed, run the disposable TLS integration test from the isolated checkout:
```sh
venv/bin/python source/tests/integration/ox_saas_tls.py
```

The test binds to loopback only, uses temporary keys and a disposable database, and terminates its own test server. It does not connect Xenus or modify the cinema application.

## Staging acceptance
Before any persistent deployment: verify available quotas rather than host-wide totals, service account isolation, writable persistent storage, dependency hashes, and independent security review. Allocate a separate CPU/RAM budget and avoid GPU access. Use a production-capable WSGI server behind a reviewed TLS proxy for external access. Provision a dedicated credential through the server and n8n secret stores; do not reuse cinema credentials. Public exposure, remote execution and automatic approvals remain prohibited. No connection is complete until authenticated external submission/status and negative authorization tests pass.
