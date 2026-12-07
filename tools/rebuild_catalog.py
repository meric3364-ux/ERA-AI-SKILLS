import json
from pathlib import Path

from search_skills import load_upstream_records
root=Path(__file__).resolve().parents[1]
records=json.loads((root/"registry.json").read_text(encoding="utf-8"))
lines=["# ERA AI Skills Catalog","","Instruction drafts, not certified or live integrations.","","[Browse the ECC skill collection](catalog/ECC.md) for upstream skill references.","","[Browse the plugin and skill collection](catalog/UPSTREAM.md) for setup links and project details."]
lines.extend(["", "[OX integrations](catalog/OX-INTEGRATIONS.md) provides workflows and quick prompts for WhatsApp, MCP and market research."])
for category in sorted({s["category"] for s in records}):
    lines.extend(["",f"## {category}",""])
    for s in sorted((s for s in records if s["category"]==category),key=lambda s:s["name"]):
        lines.append(f"- [{s['name']}]({s['path']}) — {s['description']}")
lines.extend(["", "## upstream", ""])
for skill in sorted(load_upstream_records(), key=lambda skill: skill["name"]):
    lines.append(f"- [{skill['name']}]({skill['url']}) — {skill['description']}")
(root/"CATALOG.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
