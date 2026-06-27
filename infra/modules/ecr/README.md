# ECR Module Documentation

This module provisions an Elastic Container Registry (ECR) in AWS, which is used to store and manage Docker container images.

## Usage

To use this module, include it in your Terraform configuration as follows:

```hcl
module "ecr" {
  source = "../modules/ecr"

  # Add your variables here
}
```

## Inputs

| Name            | Description                          | Type   | Default | Required |
|-----------------|--------------------------------------|--------|---------|:--------:|
| ecr_name        | The name of the ECR repository       | string | n/a     |   yes    |
| ecr_tags        | A map of tags to assign to the ECR   | map    | {}      |    no    |

## Outputs

| Name            | Description                          |
|-----------------|--------------------------------------|
| ecr_repository_uri | The URI of the ECR repository      |

## Example

```hcl
module "ecr" {
  source      = "../modules/ecr"
  ecr_name    = "my-app-repo"
  ecr_tags    = {
    Environment = "dev"
    Project     = "my-app"
  }
}
```

## Notes

- Ensure that your AWS credentials are configured properly to allow access to ECR.
- This module is designed to be simple and can be extended based on your requirements.