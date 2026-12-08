"""Loopback-only TLS staging fixture. Not a public production server."""
import argparse
import json
import os
import ssl
from pathlib import Path
from werkzeug.serving import make_server
from ox_saas_jobs import create_app

def serve(database,catalog,certificate,private_key,port):
    token=os.environ.get("OX_STAGING_TOKEN","")
    if len(token)<32:
        raise ValueError("Dedicated staging token required")
    context=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version=ssl.TLSVersion.TLSv1_2
    context.load_cert_chain(certificate,private_key)
    app=create_app(database,json.loads(Path(catalog).read_text()),token)
    server=make_server("127.0.0.1",port,app,ssl_context=context)
    server.serve_forever()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("database","catalog","certificate","private-key"):
        parser.add_argument("--"+name,type=Path,required=True)
    parser.add_argument("--port",type=int,default=8443)
    args=parser.parse_args()
    serve(args.database,args.catalog,args.certificate,args.private_key,args.port)
if __name__=="__main__": main()
