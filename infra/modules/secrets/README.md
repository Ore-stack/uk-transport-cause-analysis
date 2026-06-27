# Secrets Module Documentation

This module manages AWS Secrets Manager resources, allowing you to securely store and manage sensitive information such as API keys, database credentials, and other secrets.

## Usage

To use this module, include it in your Terraform configuration as follows:

```hcl
module "secrets" {
  source = "../modules/secrets"

  # Define your input variables here
  secret_name = "my_secret"
  secret_value = "super_secret_value"
}
```

## Inputs

| Name          | Description                          | Type   | Default | Required |
|---------------|--------------------------------------|--------|---------|:--------:|
| secret_name   | The name of the secret.              | string | n/a     | yes      |
| secret_value  | The value of the secret.             | string | n/a     | yes      |
| description    | A description of the secret.        | string | ""      | no       |
| tags          | A map of tags to assign to the secret. | map    | {}      | no       |

## Outputs

| Name          | Description                          |
|---------------|--------------------------------------|
| secret_arn    | The ARN of the created secret.      |
| secret_id     | The ID of the created secret.       |

## Example

Here is an example of how to define a secret using this module:

```hcl
module "my_secret" {
  source       = "../modules/secrets"
  secret_name  = "my_database_password"
  secret_value = "P@ssw0rd123"
  description  = "Database password for the application"
  tags         = {
    Environment = "dev"
    Project     = "my_project"
  }
}
```

## Best Practices

- Always use IAM roles with the least privilege necessary to access secrets.
- Rotate secrets regularly and use AWS Secrets Manager's built-in rotation functionality.
- Use environment variables or Terraform variables to manage sensitive values instead of hardcoding them in your configuration files.