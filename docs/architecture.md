# Telecom Data Engineering Project Architecture

## Flow

Oracle Database / API
        ↓
GCS Raw Layer
        ↓
Composer DAG
        ↓
Dataflow Processing
        ↓
BigQuery Data Warehouse
        ↓
Validation Queries
        ↓
SUCCESS Trigger File

## GCP Services Used

- Google Cloud Storage
- Dataflow
- BigQuery
- Composer
- Terraform
- Docker
- Kubernetes
- CI/CD

## Current Status

- GCS bucket created
- BigQuery dataset created
- API Dataflow pipeline completed
- Data loaded into BigQuery table: telecom_dw.api_users