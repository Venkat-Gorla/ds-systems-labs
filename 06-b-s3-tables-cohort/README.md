# Lab 06-B — Cohort Analysis using Spark and S3 Tables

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
              Cohort Analysis
                    │
          ┌─────────┼──────────┐
          │         │          │
          ▼         ▼          ▼
       Cohort    Activity    Active visitor
       month     month       count
          │         │          │
          └─────────┼──────────┘
                    │
                    ▼
            Results & Pandas Validation
```
