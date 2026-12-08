"""Read-only OX SaaS planning adapter. Python 3.9+, no external dependencies."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROUTES = {
    "crm": ["product-discovery", "data-modeling", "auth", "multi-tenancy", "api-design", "integrations"],
    "website": ["landing-page", "ui-design", "accessibility", "technical-seo", "frontend-performance"],
    "subscription": ["product-discovery", "auth", "payments", "data-modeling", "integrations"],
    "enterprise": ["architecture-primer", "multi-tenancy", "auth", "data-modeling", "api-design", "rls-audit"],
}
COMMON = ["saas-router", "secure-coding", "pre-ship-security", "deployment"]
STACKS = {
    "python": "React / Flask / SQLite prototype; evaluate database migration before production",
    "dotnet": ".NET SaaStack candidate; edition and license review required",
    "existing": "Preserve existing stack; inspect dependencies and architecture first",
}
def plan(kind, stack, catalog):
    if kind not in ROUTES or stack not in STACKS:
        raise ValueError("Unsupported project kind or stack")
    index = {}
    for entry in catalog["skills"]:
        if entry["name"] in index:
            raise ValueError("Duplicate skill name")
        index[entry["name"]] = entry
    names = list(dict.fromkeys(COMMON + ROUTES[kind]))
    skills = []
    for name in names:
        entry = index.get("martin-saas-builder/" + name)
        if not entry or entry.get("status") != "external-reference" or not entry.get("blob_sha"):
            raise ValueError("Missing verified source: " + name)
        skills.append({"name": entry["name"], "url": entry["url"], "blob_sha": entry["blob_sha"]})
    return {"schema_version": 1, "kind": kind, "stack": stack, "stack_decision": STACKS[stack],
            "skills": skills, "status": "plan-only", "external_actions": [],
            "stages": ["requirements", "architecture", "vertical-slice", "security", "test", "approval", "deployment-plan"],
            "acceptance": ["documented requirements", "reproducible build", "authentication negative tests",
                           "tenant isolation where applicable", "sandbox billing where applicable", "rollback rehearsal"],
            "approval_required": ["third-party installation", "external API calls", "production deployment", "payments"]}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--kind", choices=ROUTES, required=True)
    p.add_argument("--stack", choices=STACKS, default="existing")
    p.add_argument("--catalog", type=Path, default=ROOT / "catalog" / "SAAS-BUILDERS.json")
    args = p.parse_args()
    try:
        result = plan(args.kind, args.stack, json.loads(args.catalog.read_text(encoding="utf-8")))
    except (ValueError, KeyError, OSError, TypeError) as exc:
        p.error(str(exc))
    print(json.dumps(result, indent=2))
if __name__ == "__main__":
    main()
