provider "google" {
  project = "glassy-mystery-501407-j8"
  region  = "asia-south1"
}

resource "google_storage_bucket" "telecom_bucket" {
  name     = "telecom-data-bucket20"
  location = "ASIA-SOUTH1"
}

resource "google_bigquery_dataset" "telecom_dataset" {
  dataset_id = "telecom_dw"
  location   = "asia-south1"
}








