"""Local OX administration CLI. Fixed actions, no arbitrary commands or paths.
Run as the dedicated ox-saas account, never root.
"""
import argparse
import json
import os
import subprocess
import urllib.request
import urllib.error
from pathlib import Path
from ox_saas_operations import health

BASE=Path("/workspace/ox-saas-staging")
ACTIONS=("health","gateway-health","gateway-status")

def dispatch(action,base=BASE):
    if action not in ACTIONS:
        raise ValueError("Action not permitted")
    if action=="health":
        return health(base/"state/jobs.sqlite3")
    if action=="gateway-health":
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        try:
            with opener.open("http://127.0.0.1:18765/v1/jobs/test",timeout=5) as response:
                return {"status":"review-required","http_status":response.status}
        except urllib.error.HTTPError as exc:
            try:
                payload=json.loads(exc.read(4096))
            except (ValueError,OSError):
                payload={}
            good=exc.code==401 and payload=={"error":"unauthorized"}
            return {"status":"ok" if good else "review-required","http_status":exc.code}
        except OSError:
            return {"status":"unreachable"}
    result=subprocess.run(
        [str(base/"venv/bin/supervisorctl"),"-c",str(base/"state/supervisord.conf"),"status","ox-gateway"],
        capture_output=True,text=True,timeout=10,check=False,
        cwd=base,env={"PATH":"/usr/bin:/bin","HOME":str(base)}
    )
    fields=result.stdout.split()
    running=result.returncode==0 and fields[:2]==["ox-gateway","RUNNING"]
    return {"status":"ok" if running else "review-required","gateway_running":running}

def main():
    if os.geteuid()==0:
        raise SystemExit("Refusing root execution")
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=ACTIONS)
    args=parser.parse_args()
    try:
        print(json.dumps(dispatch(args.action),sort_keys=True))
    except (OSError,ValueError,subprocess.SubprocessError) as exc:
        print(json.dumps({"status":"error","error_type":type(exc).__name__}))
        raise SystemExit(1)
if __name__=="__main__":
    main()
