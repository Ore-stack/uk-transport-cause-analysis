# S3 Module Documentation

This module provisions an Amazon S3 bucket for storing data. It includes configurations for bucket policies, lifecycle rules, and versioning.

## Usage

To use this module, include it in your Terraform configuration as follows:

```hcl
module "s3_bucket" {
  source = "../modules/s3"

  bucket_name = "your-unique-bucket-name"
  acl         = "private"
  versioning  = true
}
```

## Inputs

| Name          | Description                          | Type   | Default | Required |
|---------------|--------------------------------------|--------|---------|:--------:|
| bucket_name   | The name of the S3 bucket.          | string | n/a     |   yes    |
| acl           | The canned ACL to apply.             | string | "private" |  no    |
| versioning    | Enable versioning on the bucket.    | bool   | false   |   no     |

## Outputs

| Name          | Description                          |
|---------------|--------------------------------------|
| bucket_id     | The ID of the S3 bucket.            |
| bucket_arn    | The ARN of the S3 bucket.           |

## Lifecycle Rules

This module can also include lifecycle rules to manage the S3 bucket's objects. You can define rules in the `lifecycle.tf` file.

## Example

An example of using this module can be found in the `examples` directory.

## Notes

- Ensure that the bucket name is globally unique across all existing bucket names in Amazon S3.
- Review AWS S3 best practices for security and performance.