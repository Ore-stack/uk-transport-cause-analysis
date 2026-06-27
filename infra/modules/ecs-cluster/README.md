# ECS Cluster Module

This module is responsible for creating an Amazon Elastic Container Service (ECS) cluster using AWS Fargate. It provides the necessary resources to run containerized applications in a serverless environment.

## Usage

To use this module, include it in your Terraform configuration as follows:

```hcl
module "ecs_cluster" {
  source = "../modules/ecs-cluster"

  cluster_name = var.cluster_name
  # Add other necessary variables here
}
```

## Inputs

| Name          | Description                          | Type   | Default | Required |
|---------------|--------------------------------------|--------|---------|:--------:|
| cluster_name  | The name of the ECS cluster          | string | n/a     |   yes    |
| ...           | Additional input variables           | ...    | ...     |   ...    |

## Outputs

| Name          | Description                          |
|---------------|--------------------------------------|
| cluster_id    | The ID of the ECS cluster            |
| cluster_name  | The name of the ECS cluster          |
| ...           | Additional output variables          |

## Example

Here is an example of how to use this module in your Terraform configuration:

```hcl
module "ecs_cluster" {
  source      = "../modules/ecs-cluster"
  cluster_name = "my-ecs-cluster"
}
```

## Notes

- Ensure that the necessary IAM roles and permissions are set up for the ECS cluster to function correctly.
- This module is designed to work with AWS Fargate, which allows you to run containers without managing servers.