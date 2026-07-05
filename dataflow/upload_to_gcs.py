from google.cloud import storage

BUCKET_NAME = "telecom-data-bucket20"
SOURCE_FILE = "telecom_recharge_clean.csv"
DESTINATION_PATH = "raw/telecom_recharge_clean.csv"

client = storage.Client()
bucket = client.bucket(BUCKET_NAME)

blob = bucket.blob(DESTINATION_PATH)
blob.upload_from_filename(SOURCE_FILE)

print(f"uploaded {SOURCE_FILE} to gs://{BUCKET_NAME}/{DESTINATION_PATH}")