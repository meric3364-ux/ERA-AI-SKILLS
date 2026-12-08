"""Trusted-server PostgreSQL record adapter. Requires psycopg 3; no connections on import."""
from contextlib import contextmanager

@contextmanager
def tenant_transaction(conn, tenant_id):
    if type(tenant_id) is not int or tenant_id <= 0:
        raise ValueError("Expected positive authenticated tenant ID")
    # Caller must resolve the tenant from server-side authentication, never request data.
    # Require an idle dedicated connection; nested transactions could retain context.
    from psycopg.pq import TransactionStatus
    if conn.info.transaction_status != TransactionStatus.IDLE:
        raise ValueError("Expected idle connection")
    with conn.transaction():
        with conn.cursor() as cur:
            cur.execute("SELECT set_config('ox_saas.tenant_id', %s, true)", (str(tenant_id),))
            yield cur

def list_records(conn, tenant_id):
    with tenant_transaction(conn, tenant_id) as cur:
        cur.execute("SELECT id,name FROM ox_saas.records ORDER BY id")
        return cur.fetchall()

def add_record(conn, tenant_id, name):
    if not isinstance(name,str) or not 1 <= len(name.strip()) <= 120:
        raise ValueError("Invalid record name")
    with tenant_transaction(conn,tenant_id) as cur:
        cur.execute("INSERT INTO ox_saas.records(tenant_id,name) VALUES (%s,%s) RETURNING id",
                    (tenant_id,name.strip()))
        return cur.fetchone()[0]
