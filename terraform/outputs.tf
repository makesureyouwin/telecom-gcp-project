output "bucket_name" {
  value = google_storage_bucket.telecom_bucket.name
}

output "bucket_url" {
  value = google_storage_bucket.telecom_bucket.url
}