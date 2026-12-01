import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
records=json.loads((root/"registry.json").read_text(encoding="utf-8"))
lines=["# ERA AI Skills Catalog","","Instruction drafts, not certified or live integrations.","","[Browse the ECC skill collection](catalog/ECC.md) for upstream skill references."]
for category in sorted({s["category"] for s in records}):
    lines.extend(["",f"## {category}",""])
    for s in sorted((s for s in records if s["category"]==category),key=lambda s:s["name"]):
        lines.append(f"- [{s['name']}]({s['path']}) — {s['description']}")
(root/"CATALOG.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
