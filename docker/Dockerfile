FROM python:3.11-slim

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir -r docker/requirements.txt

CMD ["python", "dataflow/telecom_recharge_pipeline.py"]