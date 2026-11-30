"""Verify a Phase 9 release and prepare its public download assets."""

import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


def file_digest(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def prepare(directory):
    report = json.loads((directory / "report.json").read_text(encoding="utf-8"))
    shards = report["archives"]
    require(
        (report["phase"], report["total"], report["original"],
         report["generated_instruction_drafts"]) == (9, 500_000, 500, 499_500),
        "Phase 9 totals are incorrect",
    )
    expected = [f"skills-{number:04d}.zip" for number in range(1, 101)]
    require([shard["file"] for shard in shards] == expected, "Unexpected shard list")
    require(sorted(p.name for p in directory.glob("skills-*.zip")) == expected,
            "Downloaded shard set does not match the report")
    digests = {}
    names = set()
    generated = 0
    manifest_path = directory / "manifest.jsonl"
    with manifest_path.open(encoding="utf-8") as manifest:
        for shard in shards:
            path = directory / shard["file"]
            digests[path.name] = file_digest(path)
            require(digests[path.name] == shard["sha256"], f"SHA-256 mismatch for {path.name}")
            with ZipFile(path) as bundle:
                members = bundle.infolist()
                require(len(members) == shard["entries"] == 5_000, f"Wrong count in {path.name}")
                for member in members:
                    line = manifest.readline()
                    require(line, "Manifest ended before the archives")
                    entry = json.loads(line)
                    name = entry["name"]
                    require(entry["archive"] == path.name and entry["path"] == member.filename,
                            f"Manifest path mismatch in {path.name}")
                    require(name not in names, f"Duplicate skill {name}")
                    names.add(name)
                    generated += entry["status"] == "generated-instruction-draft"
                    raw = bundle.read(member)
                    require(raw.startswith(f"---\nname: {name}\n".encode()),
                            f"Frontmatter mismatch for {name}")
                    require(hashlib.sha256(raw).hexdigest() == entry["sha256"],
                            f"Skill digest mismatch for {name}")
        require(not manifest.readline(), "Manifest contains records without archive members")
    require(len(names) == 500_000 and generated == 499_500, "Final manifest counts differ")
    with ZipFile(directory / "manifest.zip", "w", compression=ZIP_DEFLATED, compresslevel=6) as archive:
        archive.write(manifest_path, arcname=manifest_path.name)
    for name in ("manifest.zip", "report.json"):
        digests[name] = file_digest(directory / name)
    (directory / "SHA256SUMS.txt").write_text(
        "".join(f"{digest}  {name}\n" for name, digest in sorted(digests.items())),
        encoding="utf-8",
    )
    print(f"Verified {len(names):,} skills, {generated:,} generated drafts, and {len(shards)} archives")


def verify_remote(directory, metadata):
    expected = {}
    for line in (directory / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        expected[name] = digest
    expected["SHA256SUMS.txt"] = file_digest(directory / "SHA256SUMS.txt")
    assets = json.loads(metadata.read_text(encoding="utf-8"))["assets"]
    require(len(assets) == len(expected), "Release has an unexpected asset count")
    require({a["name"] for a in assets} == expected.keys(), "Release assets differ from the manifest")
    for asset in assets:
        name = asset["name"]
        require(asset["size"] == (directory / name).stat().st_size, f"Uploaded size mismatch for {name}")
        if asset.get("digest"):
            require(asset["digest"] == f"sha256:{expected[name]}", f"Uploaded SHA-256 mismatch for {name}")
    print(f"Verified {len(assets)} uploaded release assets")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("directory", type=Path)
    cli.add_argument("--remote", type=Path)
    args = cli.parse_args()
    if args.remote:
        verify_remote(args.directory, args.remote)
    else:
        prepare(args.directory)
