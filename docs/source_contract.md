- Source: https://data.sec.gov/submissions/CIK0000320193.json (updated by SEC when filings are accepted; check SEC's documentation for timing)
- Grain: one row per filing, identified by cik and accessionNumber. Include all form types.
- Primary key: cik + accessionNumber.
- Load pattern: Full snapshot fetch per CIK on each run, written with an idempotent MERGE on cik + accessionNumber. The watermark is acceptanceDateTime, used for run checks and logging. MERGE is used instead of append so reruns never create duplicate filings. Delta keeps the version history.
- Headers and limits: the User-Agent format Name email, and the SEC limit of 10 requests per second.
- Expected volume: Apple has 1,001 rows in recent plus older pages not yet counted. Add: "Apple only, the test case. Phase 2 target is 5 to 10 CIKs."
- Environment: Databricks Free Edition, Spark 4.2.0 (`spark.version`), Python 3.12.3. `requirements.txt` pins pyspark 4.1.1 and delta-spark 4.2.0, which doesn't match the runtime's Databricks Connect builds (pyspark 4.3.0.dev0, delta-spark 4.4.0). Resolve before Phase 4 tests.

## Storage
- Catalog: `sec_edgar` (created and verified)
- Schemas: `sec_edgar.bronze`, `sec_edgar.silver`, `sec_edgar.gold`
- Bronze table: `sec_edgar.bronze.submissions_raw` (raw JSON as received, plus `cik`, `load_ts`, `source_url`)
- Raw file location: `/Volumes/sec_edgar/bronze/raw_files/cik=<10-digit CIK>/load_date=<YYYY-MM-DD>/submissions.json`
- Status: catalog, schemas, and the Apple raw file (2026-12-06, 163,708 bytes) exist. Bronze table not built yet.