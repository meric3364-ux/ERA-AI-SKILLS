"""Generate a local-only Flask SaaS prototype from an approved OX plan.
No network, package installation, external API calls or deployment.
"""
import argparse
import json
import re
from pathlib import Path

APP = '''from flask import Flask, jsonify, request
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB = Path(__file__).with_name("demo.sqlite3")

def init_db():
    with sqlite3.connect(DB) as db:
        db.execute("CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")

@app.get("/health")
def health():
    return jsonify(status="ok", mode="local-demo")

@app.get("/api/items")
def items():
    init_db()
    with sqlite3.connect(DB) as db:
        rows = db.execute("SELECT id, name FROM items ORDER BY id").fetchall()
    return jsonify([dict(id=r[0], name=r[1]) for r in rows])

@app.post("/api/items")
def create_item():
    data = request.get_json(silent=True)
    name = data.get("name") if isinstance(data, dict) else None
    if not isinstance(name, str) or not name.strip() or len(name) > 120:
        return jsonify(error="name must be 1-120 characters"), 400
    init_db()
    with sqlite3.connect(DB) as db:
        cur = db.execute("INSERT INTO items(name) VALUES (?)", (name.strip(),))
        item_id = cur.lastrowid
    return jsonify(id=item_id, name=name.strip()), 201

@app.get("/")
def home():
    return app.send_static_file("index.html")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=False)
'''
HTML = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>OX SaaS local demo</title><h1>OX SaaS local demo</h1><p>Single-user synthetic data only. No authentication or production deployment.</p><form id="form"><label>Name <input id="name" required maxlength="120"></label><button>Add</button></form><p id="status" role="status"></p><ul id="items"></ul><script>
async function refresh(){const r=await fetch('/api/items');if(!r.ok)throw Error('Load failed');const list=document.getElementById('items');list.replaceChildren();for(const x of await r.json()){const li=document.createElement('li');li.textContent=x.name;list.append(li)}}
document.getElementById('form').addEventListener('submit',async e=>{e.preventDefault();try{const r=await fetch('/api/items',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:document.getElementById('name').value})});if(!r.ok)throw Error('Save failed');e.target.reset();await refresh();document.getElementById('status').textContent='Saved'}catch(e){document.getElementById('status').textContent=e.message}});refresh().catch(e=>document.getElementById('status').textContent=e.message)
</script></html>'''
TEST = '''import tempfile
import unittest
from pathlib import Path
import app as module

class DemoTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        module.DB = Path(self.tmp.name) / "test.sqlite3"
        self.client = module.app.test_client()
    def test_health(self):
        self.assertEqual(self.client.get("/health").status_code, 200)
    def test_create_and_read(self):
        self.assertEqual(self.client.post("/api/items", json={"name":"Synthetic"}).status_code, 201)
        self.assertEqual(self.client.get("/api/items").json[0]["name"], "Synthetic")
    def test_invalid(self):
        for payload in ({}, {"name": ""}, {"name": 1}, [], {"name": "x"*121}):
            self.assertEqual(self.client.post("/api/items", json=payload).status_code, 400)
    def test_home(self):
        self.assertEqual(self.client.get("/").status_code, 200)

if __name__ == "__main__":
    unittest.main()
'''
def scaffold(name, plan, parent):
    if not re.fullmatch(r"[a-z][a-z0-9-]{0,47}", name):
        raise ValueError("Invalid project name")
    if plan.get("schema_version") != 1 or plan.get("status") != "plan-only" or plan.get("stack") != "python" or plan.get("external_actions") != []:
        raise ValueError("Only Python plan-only input without external actions is supported")
    parent = Path(parent).resolve(strict=True)
    target = parent / name
    target.mkdir(exist_ok=False)
    (target / "static").mkdir()
    files = {"app.py": APP, "static/index.html": HTML, "test_app.py": TEST,
             "requirements.txt": "Flask>=3.1,<4\n",
             ".gitignore": "*.sqlite3\n__pycache__/\n.venv/\n",
             "plan.json": json.dumps(plan, indent=2),
             "README.md": "# Local demo\nSynthetic data only. Not authenticated, multi-tenant, or production-ready. Install reviewed dependencies in an isolated environment, run python -m unittest, then python app.py. Bind to localhost only.\n"}
    for path, content in files.items():
        (target / path).write_text(content, encoding="utf-8")
    return {"status":"scaffold-created", "path":str(target), "files":sorted(files), "external_actions":[]}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--name", required=True)
    p.add_argument("--plan", type=Path, required=True)
    p.add_argument("--parent", type=Path, required=True)
    a=p.parse_args()
    try:
        print(json.dumps(scaffold(a.name, json.loads(a.plan.read_text()), a.parent), indent=2))
    except (ValueError, OSError, TypeError) as exc:
        p.error(str(exc))
if __name__ == "__main__":
    main()
