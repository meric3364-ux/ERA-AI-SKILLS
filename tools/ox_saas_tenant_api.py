"""Local integration fixture for server-derived identity and PostgreSQL tenancy.
Run only with an explicitly provisioned test connection factory.
"""
from functools import wraps
from flask import Flask, jsonify, request
import ox_saas_postgres as records

def create_app(resolve_identity, connection_factory):
    """resolve_identity must authenticate the caller and return a trusted principal.
    This adapter is not an identity provider or a public gateway.
    """
    app=Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"]=16384
    def require_admin(fn):
        @wraps(fn)
        def wrapped(*args, **kwargs):
            identity=resolve_identity()
            if not isinstance(identity,dict) or type(identity.get("tenant_id")) is not int or identity["tenant_id"]<=0:
                return jsonify(error="authentication required"),401
            if identity.get("role") not in ("admin","viewer"):
                return jsonify(error="forbidden"),403
            if request.method=="POST" and identity["role"]!="admin":
                return jsonify(error="forbidden"),403
            return fn(identity["tenant_id"],*args,**kwargs)
        return wrapped
    @app.get("/api/records")
    @require_admin
    def get(tenant_id):
        with connection_factory() as conn:
            return jsonify([{"id":r[0],"name":r[1]} for r in records.list_records(conn,tenant_id)])
    @app.post("/api/records")
    @require_admin
    def add(tenant_id):
        data=request.get_json(silent=True)
        if not isinstance(data,dict) or set(data)!={"name"} or not isinstance(data["name"],str) or not 1<=len(data["name"].strip())<=120:
            return jsonify(error="invalid record"),400
        with connection_factory() as conn:
            return jsonify(id=records.add_record(conn,tenant_id,data["name"])),201
    return app
