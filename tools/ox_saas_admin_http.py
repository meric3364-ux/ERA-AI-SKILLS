"""Loopback-only OX diagnostics API. Requires a separately trusted TLS proxy."""
import hmac
import os
from flask import Flask, jsonify, request
from ox_saas_admin import dispatch, ACTIONS

def create_app(token):
    if not isinstance(token,str) or len(token)<43 or not token.isascii():
        raise ValueError("Dedicated high-entropy token required")
    app=Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"]=1024
    @app.before_request
    def authenticate():
        provided=request.headers.get("Authorization","")
        if not provided.isascii() or not hmac.compare_digest(provided,"Bearer "+token):
            return jsonify(error="unauthorized"),401
    @app.after_request
    def no_cache(response):
        response.headers["Cache-Control"]="no-store"
        return response
    @app.get("/v1/admin/<action>")
    def diagnostics(action):
        if action not in ACTIONS:
            return jsonify(error="not_found"),404
        if request.args:
            return jsonify(error="unexpected_parameters"),400
        try:
            return jsonify(dispatch(action))
        except Exception:
            return jsonify(error="diagnostic_failed"),503
    return app

def application():
    if os.geteuid()==0:
        raise RuntimeError("Refusing root execution")
    return create_app(os.environ["OX_ADMIN_TOKEN"])
