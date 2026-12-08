"""Add portable, localhost-only Docker packaging to a generated OX Python/React demo."""
import argparse
import json
from pathlib import Path

FILES = {
"Dockerfile": """FROM node:22-bookworm-slim AS frontend
WORKDIR /build
COPY frontend/package.json frontend/tsconfig.json frontend/vite.config.ts frontend/index.html ./
COPY frontend/src ./src
RUN npm install --ignore-scripts --no-audit --no-fund && npm run build
FROM python:3.12-slim-trixie
# Refresh installed packages from the official Debian repositories at build time.
RUN apt-get update && apt-get install -y --no-install-recommends --only-upgrade libssl3t64 openssl openssl-provider-legacy libzstd1 && dpkg --compare-versions "$(dpkg-query -W -f='${Version}' libssl3t64)" ge '3.5.10-1~deb13u1' && dpkg --compare-versions "$(dpkg-query -W -f='${Version}' libzstd1)" ge '1.5.7+dfsg-1+deb13u1' && rm -rf /var/lib/apt/lists/*
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN groupadd -g 10001 ox && useradd -u 10001 -g ox -M -s /usr/sbin/nologin ox && mkdir /data && chown ox:ox /data
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py container_entry.py ./
COPY --from=frontend /build/dist ./static
USER 10001:10001
EXPOSE 8000
HEALTHCHECK --interval=10s --timeout=3s --start-period=10s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health',timeout=2).close()"
CMD ["python","container_entry.py"]
""",
"container_entry.py": """from pathlib import Path
import app as demo
demo.DB=Path("/data/demo.sqlite3")
demo.init_db()
demo.app.run(host="0.0.0.0",port=8000,debug=False)
""",
"compose.yaml": """services:
  demo:
    build: .
    ports:
      - "127.0.0.1:8000:8000"
    read_only: true
    tmpfs:
      - /tmp
    volumes:
      - ox_demo_data:/data
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
    pids_limit: 128
    mem_limit: 512m
volumes:
  ox_demo_data:
""",
".dockerignore": """**
!Dockerfile
!requirements.txt
!app.py
!container_entry.py
!frontend/
!frontend/package.json
!frontend/tsconfig.json
!frontend/vite.config.ts
!frontend/index.html
!frontend/src/
!frontend/src/**
""",
"DOCKER.md": """# OX local container demo
Requires Docker Engine and Compose v2. Review dependencies and image versions before building. Run docker compose up --build and open http://127.0.0.1:8000. Stop with docker compose down. The named volume preserves synthetic demo records. Do not expose this demo publicly: it has no authentication or tenant isolation. The Flask development server is for local testing only. Images and package versions are not digest/lockfile pinned. Debian OpenSSL and Zstandard upgrades enforce minimum scanner-reported fixed versions; other vulnerabilities may remain. Do not treat a successful build as security clearance. No external services are provisioned by this generator.
"""
}
def generate(project):
    project=Path(project).resolve(strict=True)
    plan=json.loads((project/"plan.json").read_text(encoding="utf-8"))
    if not isinstance(plan,dict) or plan.get("schema_version")!=1 or plan.get("stack")!="python" or plan.get("status")!="plan-only" or plan.get("external_actions")!=[]:
        raise ValueError("Expected local Python plan")
    for name in ("app.py","requirements.txt","frontend/package.json","frontend/src/main.tsx"):
        if not (project/name).is_file():
            raise ValueError("Missing generated component: "+name)
    if any((project/name).exists() or (project/name).is_symlink() for name in FILES):
        raise FileExistsError("Existing Docker configuration")
    for name,content in FILES.items():
        with (project/name).open("x",encoding="utf-8") as handle:
            handle.write(content)
    return {"status":"docker-package-generated","files":sorted(FILES),"external_actions":[]}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project",type=Path,required=True)
    a=p.parse_args()
    try: print(json.dumps(generate(a.project),indent=2))
    except (ValueError,OSError,TypeError) as e: p.error(str(e))
if __name__=="__main__": main()
