from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.providers.google.cloud.operators.bigquery import BigQueryInsertJobOperator
from datetime import datetime

PROJECT_ID = "glassy-mystery-501407-j8"
BUCKET_NAME = "telecom-data-bucket20"
DATASET = "telecom_dw"

with DAG(
    dag_id="telecom_data_pipeline",
    start_date=datetime(2026, 7, 1),
    schedule_interval=None,
    catchup=False,
    tags=["telecom", "gcp", "dataflow", "bigquery"]
) as dag:

    start_task = BashOperator(
        task_id="start_pipeline",
        bash_command='echo "Telecom pipeline started"',
    )

    validate_api_users = BigQueryInsertJobOperator(
        task_id="validate_api_users_count",
        configuration={
            "query": {
                "query": f"""
                 SELECT COUNT(*) AS total_records
                 FROM `{PROJECT_ID}.{DATASET}.api_users`""",
                "useLegacySql": False,
            }
        },
    )

    create_success_file = BashOperator(
        task_id="create_success_file",
        bash_command=f'''echo "Pipeline completed successfully at $(date)" > /tmp/SUCCESS.flag && \
gsutil cp /tmp/SUCCESS.flag gs://{BUCKET_NAME}/trigger/SUCCESS.flag''',
    )

    end_task = BashOperator(
        task_id="end_pipeline",
        bash_command='echo "Telecom pipeline completed"',
    )

    start_task >> validate_api_users >> create_success_file >> end_task