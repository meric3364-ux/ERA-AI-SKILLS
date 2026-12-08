"""Generate an optional React/TypeScript client for the local OX Flask demo."""
import argparse
import json
from pathlib import Path

FILES = {
    "package.json": json.dumps({"name":"ox-saas-client","private":True,"version":"0.1.0","type":"module","scripts":{"dev":"vite --host 127.0.0.1","build":"tsc --noEmit && vite build"},"dependencies":{"react":"^19.0.0","react-dom":"^19.0.0"},"devDependencies":{"typescript":"~5.8.0","vite":"^6.0.0","@types/react":"^19.0.0","@types/react-dom":"^19.0.0"}},indent=2),
    "tsconfig.json": json.dumps({"compilerOptions":{"target":"ES2022","module":"ESNext","moduleResolution":"Bundler","jsx":"react-jsx","strict":True,"noEmit":True,"skipLibCheck":True},"include":["src"]},indent=2),
    "vite.config.ts": """import { defineConfig } from 'vite';
export default defineConfig({server:{host:'127.0.0.1',proxy:{'/api':'http://127.0.0.1:8000'}}});
""",
    "index.html": """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>OX SaaS local dashboard</title></head><body><div id="root"></div><script type="module" src="/src/main.tsx"></script></body></html>""",
    "src/main.tsx": """import React, {useEffect,useState} from 'react';
import {createRoot} from 'react-dom/client';
import './style.css';
type Item={id:number;name:string};
function App(){
 const [items,setItems]=useState<Item[]>([]);
 const [name,setName]=useState('');
 const [status,setStatus]=useState('');
 const [busy,setBusy]=useState(false);
 async function refresh(){const r=await fetch('/api/items');if(!r.ok)throw Error('Load failed');setItems(await r.json());}
 useEffect(()=>{refresh().catch(()=>setStatus('Unable to load data'));},[]);
 async function add(e:React.FormEvent){e.preventDefault();setBusy(true);try{const r=await fetch('/api/items',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name})});if(!r.ok)throw Error('Save failed');setName('');await refresh();setStatus('Saved');}catch{setStatus('Unable to save item');}finally{setBusy(false);}}
 return <main><header><small>OX SAAS BUILDER 360</small><h1>Local dashboard</h1><p>Single-user demo — synthetic data only.</p></header><section><h2>Records ({items.length})</h2><form onSubmit={add}><label htmlFor="name">Record name</label><input id="name" value={name} maxLength={120} required onChange={e=>setName(e.target.value)}/><button disabled={busy||!name.trim()}>Add record</button></form><p role="status">{status}</p>{items.length?<ul>{items.map(i=><li key={i.id}>{i.name}</li>)}</ul>:<p>No records yet.</p>}</section></main>;
}
createRoot(document.getElementById('root')!).render(<App/>);
""",
    "src/style.css": """*{box-sizing:border-box}body{margin:0;font:16px system-ui;background:#f3f5f8;color:#172337}main{max-width:850px;margin:auto;padding:clamp(16px,5vw,48px)}header{padding:24px;background:#172337;color:white;border-radius:12px}section{margin-top:24px;padding:24px;background:white;border:1px solid #d7dce4;border-radius:12px}form{display:grid;gap:12px}input,button{font:inherit;padding:12px;border:1px solid #68798d;border-radius:6px}button{background:#153b66;color:white}button:disabled{opacity:.65}li{padding:8px;overflow-wrap:anywhere}:focus-visible{outline:3px solid #0073cc;outline-offset:3px}""",
    ".gitignore": "node_modules/\ndist/\n",
    "README.md": "# Local React client\nSynthetic data only. No authentication or tenant isolation. Run the generated Flask backend on localhost port 8000; after dependency review run npm install and npm run dev. The Vite proxy forwards API requests locally. npm run build checks TypeScript and creates a static bundle, not a deployable integrated service.\n"
}
def generate(project):
    project = Path(project).resolve(strict=True)
    plan = json.loads((project/"plan.json").read_text(encoding="utf-8"))
    if not (project/"app.py").is_file() or plan.get("stack")!="python" or plan.get("status")!="plan-only" or plan.get("schema_version")!=1 or plan.get("external_actions")!=[]:
        raise ValueError("Expected local OX Python demo")
    target=project/"frontend"
    target.mkdir(exist_ok=False)
    (target/"src").mkdir()
    for name,content in FILES.items():
        (target/name).write_text(content,encoding="utf-8")
    return {"status":"frontend-generated","files":sorted(FILES),"external_actions":[]}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project",type=Path,required=True)
    a=p.parse_args()
    try:
        print(json.dumps(generate(a.project),indent=2))
    except (ValueError,OSError,TypeError) as e:
        p.error(str(e))
if __name__=="__main__":
    main()
