# RDS PostgreSQL Module

This module provisions an Amazon RDS PostgreSQL database instance. It includes the necessary configurations for the database instance, subnet group, and parameter group.

## Usage

To use this module, include it in your Terraform configuration as follows:

```hcl
module "rds_postgres" {
  source              = "../modules/rds-postgres"
  db_instance_class   = var.db_instance_class
  db_name             = var.db_name
  db_username         = var.db_username
  db_password         = var.db_password
  allocated_storage    = var.allocated_storage
  vpc_security_group_ids = var.vpc_security_group_ids
  subnet_group_name   = var.subnet_group_name
  parameter_group_name = var.parameter_group_name
}
```

## Inputs

| Name                     | Description                                   | Type     | Default | Required |
|--------------------------|-----------------------------------------------|----------|---------|:--------:|
| db_instance_class        | The instance type for the RDS instance       | string   | `db.t3.micro` | no |
| db_name                  | The name of the database                      | string   |         | yes |
| db_username              | The username for the database                 | string   |         | yes |
| db_password              | The password for the database                 | string   |         | yes |
| allocated_storage         | The allocated storage for the database (GB)  | number   | `20`    | no |
| vpc_security_group_ids    | List of VPC security group IDs               | list(string) |     | yes |
| subnet_group_name        | The name of the subnet group                  | string   |         | yes |
| parameter_group_name     | The name of the parameter group               | string   |         | yes |

## Outputs

| Name                     | Description                                   |
|--------------------------|-----------------------------------------------|
| db_instance_endpoint      | The endpoint of the RDS instance              |
| db_instance_id            | The ID of the RDS instance                    |
| db_instance_arn           | The ARN of the RDS instance                   |

## Notes

- Ensure that the VPC and subnet configurations are set up correctly to allow access to the RDS instance.
- The database password should be stored securely, preferably using AWS Secrets Manager.