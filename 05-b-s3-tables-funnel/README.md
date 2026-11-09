# Lab 05-B — S3 Tables and Apache Iceberg

```
                    DATA SOURCE
                         │
                         ▼
              ┌─────────────────────┐
              │   Amazon S3 Bucket  │
              │                     │
              │    funnel_analysis  │
              │    _sample.csv      │
              └──────────┬──────────┘
                         │
                      Read CSV
                         │
                         ▼
              ┌─────────────────────┐
              │     AWS Glue        │
              │     ETL Job         │
              │                     │
              │     Glue 6.0        │
              │     Python 3        │
              └──────────┬──────────┘
                         │
                         ▼
              ┌─────────────────────┐
              │   Apache Spark      │
              │                     │
              │  Read and transform │
              │  Define data types  │
              │  Derive event_ts    │
              └──────────┬──────────┘
                         │
                  Write DataFrame
                         │
                         ▼
       ┌──────────────────────────────────┐
       │         Amazon S3 Tables         │
       │                                  │
       │  Table Bucket                    │
       │  ds-systems-funnel-tables-vg     │
       │                                  │
       │  ┌────────────────────────────┐  │
       │  │       Apache Iceberg       │  │
       │  │                            │  │
       │  │  Namespace: funnel_analysis│  │
       │  │  Table: customer_events    │  │
       │  │                            │  │
       │  │  • Parquet data files      │  │
       │  │  • Table metadata          │  │
       │  │  • Snapshots and commits   │  │
       │  │  • Hidden month partition  │  │
       │  └────────────────────────────┘  │
       └──────────────────────────────────┘
                         ▲
                         │
              Iceberg REST Catalog
              AWS SigV4 authentication
                         ▲
                         │
       ┌──────────────────────────────────┐
       │        AWS Glue Data Catalog     │
       │                                  │
       │  Federated catalog integration   │
       │  s3tablescatalog                 │
       └──────────────────────────────────┘
```

> **Iceberg REST Catalog**: The catalog interface Spark uses to discover and interact with Iceberg tables in S3 Tables. AWS SigV4 provides request authentication.

## Funnel Analysis

```
             Amazon S3 Tables
                    │
                    ▼
          Iceberg: customer_events
                    │
                    │ Read through
                    │ Iceberg REST Catalog
                    ▼
               AWS Glue Job
                    │
                    ▼
               Apache Spark
                    │
                    ▼
              Funnel Analysis
                    │
          ┌─────────┼──────────┐
          │         │          │
          ▼         ▼          ▼
       Views    Add to Cart  Transactions
          │         │          │
          └─────────┼──────────┘
                    │
                    ▼
            Results / Validation
```
