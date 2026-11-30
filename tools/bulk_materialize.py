"""Render every selected catalog entry as a standalone SKILL.md draft in sharded ZIP archives.
Python 3.9+. No external dependencies. No automatic installation or execution.
"""
import argparse, hashlib, json, os, re, shutil, tempfile, zipfile
from pathlib import Path
from scale_catalog import ROOT, TARGETS, records, inputs

def sha(data): return hashlib.sha256(data).hexdigest()

def render(record, base, procedures):
    if record["status"] != "generated-candidate":
        return base[record["name"]]["content"]
    name=record["name"]
    seed=base[record["base_skill"]]
    activity=procedures["activities"][record["activity"]]
    context=procedures["contexts"][record["context"]]
    description=record["description"]+". Draft specialization; review before use."
    body=seed["content"].split("\n---\n",1)[1].strip()
    return ("---\nname: "+name+"\ndescription: "+json.dumps(description,ensure_ascii=False)+"\n---\n\n"
            "# "+record["base_skill"]+" — "+record["activity"]+" — "+record["context"]+"\n\n"
            "Status: generated instruction draft; not behavior-tested or certified.\n\n"
            "## Activation\nUse only when the requested base capability, activity and operating context all match. "
            "If the combination is unsuitable, explain why and use the appropriate base skill instead.\n\n"
            "## Inputs\nCollect the requested deliverable, authorized source evidence, relevant versions, applicable constraints and missing prerequisites.\n\n"
            "## Specialized procedure\n1. Establish scope and authorization. Identify the applicable base requirements.\n"
            "2. "+activity+"\n3. Apply these operating constraints: "+context+"\n"
            "4. Apply the relevant portions of the base instructions below. Do not execute unrelated actions.\n"
            "5. Record findings, evidence, assumptions, exceptions and next steps.\n\n"
            "## Output contract\nReturn the requested artifact or findings, traceable evidence, validation results, limitations and review requirements. "
            "Distinguish proposed actions from completed actions.\n\n"
            "## Acceptance tests\n- Matching request: apply the base capability and the specialized activity and context.\n"
            "- Mismatched context: decline this specialization and identify a better fit.\n"
            "- Missing evidence or permissions: report the gap without inventing results.\n"
            "- External action: do not claim success unless the authorized action actually succeeds.\n\n"
            "## Boundaries\nDo not expose secrets or private data. Use synthetic data for tests. Do not execute consequential actions without required authorization. "
            "Generated instructions require human review and task-specific testing before production use.\n\n"
            "## Base capability instructions\n"+body+"\n")

def build(phase, destination, shard_size=5000):
    if not 1<=shard_size<=10000: raise ValueError("shard size must be 1–10000")
    destination=destination.resolve()
    if destination.exists(): raise FileExistsError(destination)
    destination.parent.mkdir(parents=True,exist_ok=True)
    seeds,axes=inputs()
    procedures=json.loads((ROOT/"catalog/procedures.json").read_text(encoding="utf-8"))
    if set(procedures["activities"])!=set(axes["activities"]) or set(procedures["contexts"])!=set(axes["contexts"]):
        raise ValueError("Procedure coverage mismatch")
    base={}
    for s in seeds:
        path=(ROOT/s["path"]).resolve()
        if not path.is_relative_to(ROOT/"skills"): raise ValueError("Unsafe base path")
        content=path.read_text(encoding="utf-8")
        if not content.startswith("---\n") or "\n---\n" not in content[4:]: raise ValueError("Invalid base frontmatter")
        base[s["name"]]={**s,"content":content}
    temp=Path(tempfile.mkdtemp(prefix=".era-build-",dir=destination.parent))
    seen=set(); shards=[]; z=None; total=0; generated=0
    try:
        with (temp/"manifest.jsonl").open("w",encoding="utf-8") as manifest:
            for record in records(phase):
                name=record["name"]; category=record["category"]
                if not all(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",v) for v in (name,category)) or len(name)>64:
                    raise ValueError("Invalid skill identifier")
                if name in seen: raise ValueError("Duplicate skill identifier")
                seen.add(name)
                if total%shard_size==0:
                    if z is not None: z.close()
                    filename=f"skills-{len(shards)+1:04d}.zip"
                    shards.append(filename)
                    z=zipfile.ZipFile(temp/filename,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=3)
                content=render(record,base,procedures).encode("utf-8")
                if not content.startswith(("---\nname: "+name+"\n").encode()):
                    raise ValueError("Skill frontmatter name mismatch")
                path=f"skills/{category}/{name}/SKILL.md"
                z.writestr(path,content)
                status="generated-instruction-draft" if record["status"]=="generated-candidate" else record["status"]
                generated+=int(status=="generated-instruction-draft")
                manifest.write(json.dumps({**record,"status":status,"path":path,"archive":shards[-1],"sha256":sha(content)},ensure_ascii=False)+"\n")
                total+=1
        if z is not None: z.close(); z=None
        if total!=TARGETS[phase] or generated!=total-500: raise ValueError("Unexpected totals")
        report={"phase":phase,"total":total,"original":500,"generated_instruction_drafts":generated,"archives":[]}
        for filename in shards:
            with zipfile.ZipFile(temp/filename) as archive:
                if archive.testzip() is not None: raise ValueError("Archive integrity check failed")
                count=len(archive.infolist())
            with (temp/filename).open("rb") as f:
                digest=hashlib.sha256()
                for chunk in iter(lambda:f.read(1048576),b""): digest.update(chunk)
            report["archives"].append({"file":filename,"entries":count,"sha256":digest.hexdigest()})
        if sum(a["entries"] for a in report["archives"])!=total: raise ValueError("Archive count mismatch")
        (temp/"report.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
        temp.rename(destination)
        print(json.dumps({k:v for k,v in report.items() if k!="archives"}))
    except BaseException:
        if z is not None: z.close()
        shutil.rmtree(temp,ignore_errors=True)
        raise

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--phase",type=int,choices=TARGETS,default=9)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--shard-size",type=int,default=5000)
    a=p.parse_args()
    build(a.phase,a.output,a.shard_size)
if __name__=="__main__": main()
