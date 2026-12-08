# V2 release acceptance checklist

Development candidate only. No production approval.

- [ ] Freeze and audit exact Python and npm dependency lockfiles and hashes.
- [ ] Rebuild pinned base images and scan final runtime; review builder security separately.
- [ ] Verify source registry and release ZIP.
- [ ] Sign approved archive with an operator-controlled Ed25519 key; distribute public key fingerprint via an independent trusted channel. Never store the private key in Git.
- [ ] Verify hosted catalog backend indexes the exact master skill.
- [ ] Verify an authorized HTTPS test gateway with a dedicated credential; no remote approval route.
- [ ] Integrate authenticated identity with server-derived tenant mapping, test isolation, session expiry and CSRF.
- [ ] Implement individual service identities, quotas, audit retention, recovery, backups and monitoring.
- [ ] Review licensing, dependencies and threat model; obtain independent security review.
- [ ] Obtain explicit production authorization.

CI signing validation uses a disposable key solely to test signing, verification and rejection of modified artifacts. It does not issue a trusted publisher signature.
