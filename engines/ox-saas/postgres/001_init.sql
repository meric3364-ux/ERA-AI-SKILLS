-- Local sandbox migration. Run as a separate migration owner, never the app login.
BEGIN;
CREATE SCHEMA ox_saas;
REVOKE ALL ON SCHEMA ox_saas FROM PUBLIC;
CREATE ROLE ox_saas_runtime NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
CREATE TABLE ox_saas.tenants(id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,name text UNIQUE NOT NULL);
CREATE TABLE ox_saas.records(id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,tenant_id bigint NOT NULL REFERENCES ox_saas.tenants(id),name text NOT NULL CHECK(length(btrim(name)) BETWEEN 1 AND 120));
CREATE INDEX records_tenant_idx ON ox_saas.records(tenant_id,id);
-- Context must be set by trusted authenticated server code inside each transaction.
-- A direct SQL client using the runtime role can change this setting; not a boundary against that client.
CREATE FUNCTION ox_saas.current_tenant() RETURNS bigint LANGUAGE sql STABLE SET search_path=pg_catalog AS $$
 SELECT NULLIF(current_setting('ox_saas.tenant_id',true),'')::bigint
$$;
REVOKE ALL ON FUNCTION ox_saas.current_tenant() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION ox_saas.current_tenant() TO ox_saas_runtime;
ALTER TABLE ox_saas.records ENABLE ROW LEVEL SECURITY;
ALTER TABLE ox_saas.records FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_records ON ox_saas.records TO ox_saas_runtime
 USING (tenant_id=ox_saas.current_tenant()) WITH CHECK (tenant_id=ox_saas.current_tenant());
GRANT USAGE ON SCHEMA ox_saas TO ox_saas_runtime;
GRANT SELECT,INSERT ON ox_saas.records TO ox_saas_runtime;
GRANT USAGE ON SEQUENCE ox_saas.records_id_seq TO ox_saas_runtime;
COMMIT;
