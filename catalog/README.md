# ERA scalable candidate catalog

The generator combines the 500 original instruction drafts with 25 activity types and 40 deployment contexts to create a deterministic namespace of candidate specializations. These are variations, not independent validated integrations. Phase 9 indexes 500,000 total records (500 original drafts and 499,500 generated candidates). Supplemental workflows with `catalog_seed: false` are available through the main registry. No third-party plugins are imported by this process.

```sh
python3 tools/scale_catalog.py --phase 9 --output catalogs/phase9.db
python3 tools/query_scaled_catalog.py catalogs/phase9.db swift --limit 20
python3 -m unittest discover -s tests -p 'test_scale_catalog.py'
```

Use phases 4–9 with distinct output paths to build intermediate catalogs. Materialize a selected candidate using tools/materialize_candidate.py and a candidate ID returned by search. Review and test the draft before installation. Do not commit databases or confidential data.

## Verification

See [verification.json](verification.json) for raw combination-count checks. Candidate identifiers now use a 128-bit SHA-256 prefix of a structured tuple; regenerate any older candidate databases before materialization. Python execution and behavioral tests are separate checks.
