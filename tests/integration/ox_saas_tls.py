"""TLS integration test with a disposable certificate, database and token."""
import json
import os
import secrets
import ssl
import subprocess
import sys
import tempfile
import time
import urllib.request
import urllib.error
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"tools"))
from ox_saas_jobs import inspect_local
import socket

def main():
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)
        cert,key=p/"cert.pem",p/"key.pem"
        subprocess.run(["openssl","req","-x509","-newkey","rsa:2048","-nodes","-days","1","-subj","/CN=localhost","-addext","subjectAltName=IP:127.0.0.1,DNS:localhost","-keyout",str(key),"-out",str(cert)],check=True,capture_output=True)
        with socket.socket() as s:
            s.bind(("127.0.0.1",0))
            port=s.getsockname()[1]
        token=secrets.token_urlsafe(48)
        db=p/"jobs.sqlite3"
        proc=subprocess.Popen([sys.executable,str(ROOT/"tools/ox_saas_staging.py"),"--database",str(db),"--catalog",str(ROOT/"catalog/SAAS-BUILDERS.json"),"--certificate",str(cert),"--private-key",str(key),"--port",str(port)],env={**os.environ,"OX_STAGING_TOKEN":token},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        try:
            context=ssl.create_default_context(cafile=str(cert))
            base=f"https://127.0.0.1:{port}"
            payload={"schema_version":1,"operation":"python-docker","name":"ox-tls-test","kind":"crm"}
            def call(path,body=None,authorized=True,method=None,ctx=context):
                headers={"Authorization":"Bearer "+token} if authorized else {}
                if body is not None: headers["Content-Type"]="application/json"
                req=urllib.request.Request(base+path,data=json.dumps(body).encode() if body is not None else None,headers=headers,method=method)
                try:
                    with urllib.request.urlopen(req,context=ctx,timeout=3) as r:
                        return r.status,json.load(r)
                except urllib.error.HTTPError as e:
                    return e.code,None
            for _ in range(50):
                if proc.poll() is not None: raise RuntimeError("Staging process exited")
                try:
                    if call("/v1/jobs/unknown",authorized=False)[0]==401: break
                except (OSError,urllib.error.URLError): time.sleep(.1)
            else: raise RuntimeError("Staging startup timeout")
            assert call("/v1/jobs",payload,False)[0]==401
            try:
                call("/v1/jobs/unknown",ctx=ssl.create_default_context())
            except urllib.error.URLError as e:
                assert isinstance(e.reason,ssl.SSLCertVerificationError)
            else: raise AssertionError("Untrusted certificate accepted")
            assert call("/v1/jobs",{**payload,"operation":"shell"})[0]==400
            code,job=call("/v1/jobs",payload)
            assert code==202 and job["state"]=="pending"
            assert call("/v1/jobs/"+job["id"])[1]["state"]=="pending"
            assert call("/v1/jobs/"+job["id"]+"/approve",{},method="POST")[0]==404
            assert inspect_local(db,job["id"])["state"]=="pending"
            assert not (p/"ox-tls-test").exists()
            print("TLS staging submission, certificate verification and approval isolation passed")
        finally:
            proc.terminate()
            try: proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
if __name__=="__main__": main()
