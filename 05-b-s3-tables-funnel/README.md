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
       │  │  • Metadata and manifests  │  │
       │  │  • Snapshot-based commits  │  │
       │  │  • Hidden month partition  │  │
       │  └────────────────────────────┘  │
       └──────────────────────────────────┘
                         ▲
                         │
                   Iceberg REST Catalog
                + AWS SigV4 authentication
                         ▲
                         │
              ┌─────────────────────────┐
              │  AWS Glue Data Catalog  │
              │                         │
              │  Federated catalog      │
              │  s3tablescatalog        │
              └─────────────────────────┘
```

> **Iceberg REST Catalog**: The interface Spark uses to discover and interact with the Iceberg table. AWS SigV4 signs requests.
