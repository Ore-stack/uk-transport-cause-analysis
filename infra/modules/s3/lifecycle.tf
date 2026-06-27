resource "aws_s3_bucket" "example" {
  bucket = var.bucket_name
  acl    = var.acl

  lifecycle {
    prevent_destroy = true
  }

  versioning {
    enabled = var.versioning_enabled
  }

  tags = var.tags
}

resource "aws_s3_bucket_lifecycle_configuration" "example" {
  bucket = aws_s3_bucket.example.id

  rule {
    id     = "expire-old-versions"
    status = "Enabled"

    noncurrent_version_expiration {
      days = var.noncurrent_version_expiration_days
    }

    expiration {
      days = var.expiration_days
    }
  }
}