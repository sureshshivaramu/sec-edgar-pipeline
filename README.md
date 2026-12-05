# sec-edgar-pipeline

Building an end-to-end incremental pipeline for SEC EDGAR filings: Bronze, Silver, SCD2 company dimension, Gold star schema, tests, and CI/CD.

**Status:** In progress (Phase 0: setup)


## Runtime

- Environment: Databricks Free Edition (serverless compute)
- Python (Databricks runtime): 3.12.3
- Spark (Databricks runtime): 4.2.0
- Dependencies: pinned in `requirements.txt`, which is the source of truth
- Pinned for CI: `pyspark==4.2.1`, `delta-spark==4.2.0`
- CI Python version: 3.12 (PySpark 4.2.1 requires Python >=3.10; matches Databricks runtime 3.12.3)
- Known gap: Delta Lake's compatibility table has no release for Spark 4.2. CI pins delta-spark 4.2.0, the closest supported line. The Databricks runtime uses its own Delta build, so CI results approximate production behaviour.