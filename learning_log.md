# Learning log: sec-edgar-pipeline

## Phase 0: Setup (complete)

### What I built
- Repo, .gitignore, README
- Databricks Git folder connected to GitHub
- requirements.txt pinned to pyspark==4.1.1, delta-spark==4.2.0
- CI workflow (ci.yml) on Python 3.12, running ruff
- Branch protection on main requiring PRs and the test job
- PR #1 merged through CI

### What I can explain
- Version control (GitHub) vs CI (automated checks) vs CD (automated deployment)
- Why a CI check only protects main if it runs before merge
- Why pins must satisfy each other's dependency requirements, not just a compatibility table
- Why the runtime version must be checked before pinning
- Why a ruleset needs the exact job name

### Mistakes and lessons
- Pinned PySpark 3.5 and Delta 3.2 before checking the runtime (Spark 4.2). Lesson: check the runtime first.
- Committed directly to main before branch protection. Lesson: use branches and PRs from the start.
- delta-spark 4.2.0 needs pyspark <=4.1.1. Lesson: check the package's dependency metadata, not only the compatibility table.

### Open questions
- (none yet)

### Next step
- Phase 1: source contract