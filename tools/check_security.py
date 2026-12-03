"""Check tracked files for common secret formats and validate upstream pins."""
import json
import re
import subprocess
from pathlib import Path

from ox import load_routes
from search_skills import ROOT, load_records

SHA = re.compile(r"[0-9a-f]{40}")
SECRET = re.compile(
    rb"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----"
    rb"|\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{50,})\b"
    rb"|\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"
    rb"|\bsk-(?:proj-)?[A-Za-z0-9_-]{32,}\b"
)


def main():
    errors = []
    load_routes(load_records())
    plugins = json.loads((ROOT / ".claude-plugin/marketplace.json").read_bytes())["plugins"]
    upstream = json.loads((ROOT / "catalog/upstream.json").read_bytes())
    ecc = json.loads((ROOT / "catalog/ecc.json").read_bytes())
    for name, pin in [(p["name"], p["source"]["sha"]) for p in plugins] + [
        (row["repository"], row["revision"]) for row in [*upstream, ecc]
    ]:
        if not SHA.fullmatch(pin):
            errors.append(f"Invalid upstream revision for {name}")

    paths = subprocess.check_output(["git", "ls-files", "--stage", "-z"], cwd=ROOT)
    for entry in paths.split(b"\0"):
        if not entry:
            continue
        metadata, raw_path = entry.split(b"\t", 1)
        mode = metadata.split()[0]
        name = raw_path.decode("utf-8")
        path = ROOT / name
        if mode == b"160000":
            continue
        if mode == b"120000" or path.is_symlink():
            errors.append(f"Tracked symlink: {name}")
            continue
        if (path.name.startswith(".env") and path.name != ".env.example") or path.suffix in {".pem", ".key"}:
            errors.append(f"Credential-like filename: {name}")
        if SECRET.search(path.read_bytes()):
            errors.append(f"Potential credential in {name}")
    for error in errors:
        print(error)
    print(f"Security checks returned {len(errors)} findings")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
