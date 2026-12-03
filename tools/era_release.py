"""Install and activate a reviewed ERA revision in a user-owned directory."""
import argparse
import io
import os
import re
import stat
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

COMMIT = re.compile(r"[0-9a-f]{40}")
SOURCE = Path(__file__).resolve().parents[1]
FILES = ("README.md", "CATALOG.md", "registry.json", "tools", "skills", "catalog", "assets", "docs")


def git(*args):
    return subprocess.run(
        ["git", "-C", str(SOURCE), *args], capture_output=True, check=True, timeout=60
    ).stdout


def version(value):
    if not COMMIT.fullmatch(value):
        raise ValueError("Supply the complete 40-character SHA of a reviewed revision")
    return value


def release_path(prefix, revision):
    return prefix / "releases" / version(revision)


def check_release(release):
    subprocess.run(
        [sys.executable, str(release / "tools" / "validate.py")], check=True, timeout=60
    )
    subprocess.run(
        [sys.executable, str(release / "tools" / "ox.py"), "doctor", "--catalog-only"],
        check=True, timeout=30,
    )


def extract_snapshot(data, destination):
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for item in archive.infolist():
            parts = item.filename.rstrip("/").split("/")
            if any(not re.fullmatch(r"[a-zA-Z0-9_.-]+", part) or part in (".", "..")
                   or part.endswith(".") or (Path(part).is_reserved()) for part in parts):
                raise ValueError("Unsafe file path in release archive")
            mode = stat.S_IFMT(item.external_attr >> 16)
            if mode not in (0, stat.S_IFDIR, stat.S_IFREG):
                raise ValueError("Release archive contains a link or special file")
            target = destination.joinpath(*parts)
            if item.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as output:
                    output.write(archive.read(item))


def activate(prefix, revision):
    with tempfile.TemporaryDirectory(prefix=".activate-", dir=prefix) as scratch:
        pointer = Path(scratch) / "active"
        pointer.write_text(revision + "\n", encoding="ascii")
        os.replace(pointer, prefix / "active")


def install(prefix, revision):
    target = release_path(prefix, revision)
    if not target.exists():
        snapshot = git("archive", "--format=zip", revision, *FILES)
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=".install-", dir=target.parent) as scratch:
            staging = Path(scratch) / "release"
            staging.mkdir()
            extract_snapshot(snapshot, staging)
            check_release(staging)
            try:
                staging.rename(target)
            except OSError:
                if not target.is_dir():
                    raise
                check_release(target)
    else:
        check_release(target)
    activate(prefix, revision)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", type=Path, default=Path.home() / ".era-ai-skills")
    commands = parser.add_subparsers(dest="command", required=True)
    for action in ("install", "rollback"):
        commands.add_parser(action).add_argument("revision")
    commands.add_parser("status")
    launch = commands.add_parser("ox")
    launch.add_argument("args", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    prefix = args.prefix.expanduser().resolve()
    try:
        if sys.version_info < (3, 10) or sys.platform not in ("linux", "darwin", "win32"):
            raise ValueError("ERA requires Python 3.10+ on Linux, macOS or Windows")
        if args.command == "install":
            install(prefix, args.revision)
        elif args.command == "rollback":
            target = release_path(prefix, args.revision)
            if not (target / "tools" / "ox.py").is_file():
                raise ValueError("Rollback target is not installed")
            check_release(target)
            activate(prefix, args.revision)
        active = version((prefix / "active").read_text(encoding="ascii").strip())
        entry = release_path(prefix, active) / "tools" / "ox.py"
        if not entry.is_file():
            raise ValueError("Active release files are missing")
        if args.command == "ox":
            return subprocess.run([sys.executable, str(entry), *args.args]).returncode
        print(f"Active revision {active}")
        print(f"OX entry point {entry}")
        return 0
    except FileNotFoundError:
        parser.exit(1, "No active release, Git executable or required file found. Verify prerequisites and the installation.\n")
    except (subprocess.SubprocessError, zipfile.BadZipFile):
        parser.exit(1, "Release check failed. Verify the revision and installed prerequisites.\n")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    sys.exit(main())
