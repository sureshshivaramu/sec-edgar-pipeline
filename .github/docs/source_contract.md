- Source: https://data.sec.gov/submissions/CIK0000320193.json
- Grain: what one row represents (for example, one filing per CIK per accession number).
- Primary key: the column or columns that uniquely identify a row.
- Load pattern: full snapshot or incremental, and what the incremental key is.
- Headers and limits: required User-Agent format and the 10-requests-per-second limit.
- Expected volume: rough row count per run.
- Environment: the Spark version the Databricks job actually reports (run spark.version in a notebook cell and paste the result). Note the pyspark pin mismatch here.

## Storage
- Catalog: `sec_edgar` (created and verified)
- Schemas: `sec_edgar.bronze`, `sec_edgar.silver`, `sec_edgar.gold`
- Bronze table: `sec_edgar.bronze.submissions_raw` (raw JSON as received, plus `cik`, `load_ts`, `source_url`)
- Raw file location: not decided yet. `/tmp` is for exploration only.
- Status: catalog and schemas exist. No pipeline tables built yet.