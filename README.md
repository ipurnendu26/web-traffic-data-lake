# Serverless Web Traffic Data Lake and Governance Platform

An end-to-end AWS data engineering project that transforms raw web-server logs into partitioned, queryable Parquet datasets while demonstrating data quality, access control, analytics, and operational monitoring.

## Business problem

Raw application logs are inexpensive to collect but difficult to analyze reliably. They commonly contain inconsistent timestamps, malformed status codes, invalid response times, mixed casing, and sensitive identifiers. This project implements a serverless pipeline that cleans those records and exposes governed analytical data for operational and business reporting.

## Architecture

```text
Synthetic web logs
    -> Amazon S3 raw zone
    -> AWS Glue Data Catalog
    -> AWS Glue / PySpark transformation
    -> S3 curated Parquet partitions
    -> Amazon Athena SQL
    -> QuickSight or downstream BI tools

Governance: AWS Lake Formation
Monitoring: Amazon CloudWatch and SNS
```

## Engineering highlights

- Cleans malformed status codes and invalid response times
- Normalizes timestamps, URLs, country codes, and device types
- Derives status and latency categories
- Converts CSV records to Snappy-compressed Parquet
- Partitions curated data by year, month, and day
- Provides reusable Athena DDL and analytical SQL
- Demonstrates Lake Formation data filters for sensitive identifiers
- Includes CloudWatch-oriented input/output metrics

## Technology stack

| Layer | Technology |
|---|---|
| Storage | Amazon S3 |
| Processing | AWS Glue, PySpark |
| Catalog | AWS Glue Data Catalog |
| Governance | AWS Lake Formation |
| Analytics | Amazon Athena, SQL |
| Monitoring | Amazon CloudWatch, SNS |
| Visualization | Amazon QuickSight or Excel |
| Local data generation | Python, Pandas, NumPy |

## Repository structure

```text
.
├── data/                         # Sample or locally generated data
├── docs/screenshots/             # Deployment and result evidence
├── scripts/
│   ├── generate_logs.py          # Reproducible synthetic log generator
│   └── web_logs_curator.py       # AWS Glue PySpark transformation
├── sql/
│   ├── 01_ddl_setup.sql          # Athena database/table setup
│   └── 02_analytics.sql          # Analytical queries
├── Project_FinalReport_A20576257.pdf
├── requirements.txt
└── README.md
```

## Local validation

Create a virtual environment and install the local development dependencies:

```bash
python -m venv .venv
source .venv/bin/activate        # macOS/Linux
# .venv\Scripts\Activate.ps1   # Windows PowerShell
pip install -r requirements.txt
```

Generate the deterministic sample dataset:

```bash
python scripts/generate_logs.py
```

The generator uses a fixed random seed so results can be reproduced. AWS Glue libraries are provided by the managed Glue runtime and are not installed from this requirements file.

## AWS deployment flow

1. Upload the generated CSV file to an S3 raw-zone prefix.
2. Run a Glue crawler or define the schema using `sql/01_ddl_setup.sql`.
3. Configure an AWS Glue job with `scripts/web_logs_curator.py`.
4. Supply the required Glue arguments:
   - `--JOB_NAME`
   - `--BUCKET_NAME`
5. Run the transformation and verify curated Parquet partitions.
6. Execute `sql/02_analytics.sql` in Athena.
7. Apply Lake Formation permissions and data filters for restricted roles.
8. Configure CloudWatch alarms and SNS notifications for failed jobs.

## Demonstration results

The included deterministic sample contains 1,005 records, including deliberately malformed rows for pipeline validation. The project report documents the resulting quality checks, latency categories, status-code analysis, and security configuration.

These figures describe synthetic demonstration data and should not be interpreted as production workload benchmarks.

## Data governance

The design separates raw and curated storage and demonstrates restricted access to identifiers such as `user_id` and `session_id`. Production deployments should additionally include encryption, least-privilege IAM policies, retention rules, audit logging, and infrastructure-as-code review.

## Current limitations

- AWS resources are currently configured manually rather than through Terraform or CloudFormation.
- The included dataset is synthetic.
- Glue transformations require an AWS Glue-compatible runtime for full execution.
- Automated infrastructure and integration tests are planned.

## Roadmap

- Add Terraform modules for S3, Glue, Athena, Lake Formation, CloudWatch, and IAM
- Add PySpark transformation tests with fixture data
- Add data-quality thresholds and failure handling
- Add cost and partition-pruning benchmarks
- Publish sanitized architecture and query-result screenshots

## Author

**Purnendu Kale**  
[LinkedIn](https://www.linkedin.com/in/purnendukale/) · [GitHub](https://github.com/ipurnendu26)
