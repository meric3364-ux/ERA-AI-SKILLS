#!/usr/bin/env bash
# One-time local installation of the read-only OX administration CLI.
# Run from an authorized Jupyter root terminal. No SSH or service changes.
set -euo pipefail
umask 077
BASE=/workspace/ox-saas-staging
REV=4183518ba8f178f256762b31f53f868143d124c4
test "$(id -u)" = 0
id ox-saas >/dev/null
test -d "$BASE/source/.git"
test -x "$BASE/venv/bin/python"
test -f "$BASE/state/jobs.sqlite3"
runuser -u ox-saas -- bash -s -- "$BASE" "$REV" <<'OX'
set -euo pipefail
umask 077
base="$1"
rev="$2"
cd "$base"
test "$(git -C source remote get-url origin)" = https://github.com/meric3364-ux/ERA-AI-SKILLS.git
git -C source fetch --no-tags origin "$rev"
test "$(git -C source rev-parse FETCH_HEAD)" = "$rev"
tmp=$(mktemp -d "$base/admin-candidate.XXXXXX")
trap 'rm -f "$tmp/ox_saas_admin.py"; rmdir "$tmp" 2>/dev/null || true' EXIT
git -C source show "$rev:tools/ox_saas_admin.py" > "$tmp/ox_saas_admin.py"
test "$(git hash-object "$tmp/ox_saas_admin.py")" = 8b9c824aad711e0b85a22ea4d29ed0ce00a90382
for action in health gateway-health gateway-status; do
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$base/source/tools" "$base/venv/bin/python" "$tmp/ox_saas_admin.py" "$action"
done
test ! -e "$base/state/ox_saas_admin.py"
test ! -L "$base/state/ox_saas_admin.py"
install -m 600 "$tmp/ox_saas_admin.py" "$base/state/ox_saas_admin.py"
echo "OX LOCAL ADMINISTRATION INSTALLED"
echo "No SSH authorization or remote service modified"
OX
