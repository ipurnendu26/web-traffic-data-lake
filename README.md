# Serverless Web Traffic Data Lake

An AWS data-engineering project that converts deliberately messy web logs into governed, partitioned analytics data. It demonstrates reproducible data generation, PySpark transformation in AWS Glue, Parquet optimization, Athena SQL and Lake Formation access controls.

## System design

Synthetic CSV logs → S3 raw zone → Glue crawler → PySpark curation → partitioned Parquet → Athena analytics and Lake Formation controls.

The repository contains implementation scripts and screenshots from a project deployment. Cloud resources are not provisioned automatically; account-specific IAM, S3, Glue, Lake Formation and monitoring configuration must be created in the target AWS account.

## Pipeline behavior

- rejects invalid HTTP status values and negative or extreme response times;
- normalizes timestamps, countries, device types and URL paths;
- derives status classes and response-time buckets;
- writes Snappy-compressed Parquet partitioned by year, month and day;
- records input, output and dropped-row metrics;
- supports Athena queries for traffic, errors, latency and popular pages.

## Reproduce the input data

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements-dev.txt
    python scripts/generate_logs.py --rows 200000 --seed 42
    pytest -q

On Windows, activate with .venv\Scripts\activate. The default output is data/raw/messy_logs_batch1.csv. Five deliberate quality cases are added to the requested valid-row count.

## Deploy the AWS portion

1. Upload the generated CSV to the raw S3 prefix.
2. Configure a Glue crawler for database web_traffic_raw_db and table web_logs.
3. Run scripts/web_logs_curator.py as an AWS Glue job with JOB_NAME and BUCKET_NAME arguments.
4. Replace the bucket placeholder in sql/01_ddl_setup.sql, run the DDL in Athena and repair partitions.
5. Run sql/02_analytics.sql.
6. Apply Lake Formation column filters for user_id and session_id where restricted analyst access is required.

## Evidence and sample findings

The included screenshots document Glue execution, catalog updates, Lake Formation permissions and Athena query results. A recorded 1,005-row demonstration retained 1,001 rows after validation, a **99.6% acceptance rate**. These figures describe that reproducible synthetic demonstration, not production traffic.

![Glue ETL job](docs/screenshots/ETLJobRun_Updated.png)
![Athena analytics](docs/screenshots/Athena_queries_updates.png)

## Repository layout

- scripts/generate_logs.py — parameterized synthetic-data generator
- scripts/web_logs_curator.py — AWS Glue/PySpark transformation job
- sql/01_ddl_setup.sql — Athena external-table setup
- sql/02_analytics.sql — analytical queries
- data/ — small reproducible samples
- docs/screenshots/ — deployment evidence
- Project_FinalReport_A20576257.pdf — project report

## Limitations

The source data is synthetic. Infrastructure-as-code, automated AWS deployment and cost benchmarking are outside the current scope. Lake Formation and CloudWatch behavior depends on account configuration not stored in this repository.

## License

MIT
