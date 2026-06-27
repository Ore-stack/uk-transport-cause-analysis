# ECS Service Module

This module is responsible for creating an Amazon ECS service that runs on AWS Fargate. It manages the deployment of containerized applications, ensuring that the desired number of tasks are running and handling load balancing through an Application Load Balancer (ALB).

## Usage

To use this module, include it in your Terraform configuration as follows:

```hcl
module "ecs_service" {
  source = "../modules/ecs-service"

  # Required variables
  cluster_name = module.ecs_cluster.cluster_name
  task_definition = module.ecs_task_definition.task_definition_arn
  desired_count = 2
  # Add other necessary variables here
}
```

## Inputs

| Name                | Description                                   | Type   | Default | Required |
|---------------------|-----------------------------------------------|--------|---------|----------|
| cluster_name        | The name of the ECS cluster                   | string | n/a     | yes      |
| task_definition     | The ARN of the task definition                | string | n/a     | yes      |
| desired_count       | The desired number of tasks to run           | number | 1       | no       |
| ...                 | Additional variables as needed                |        |         |          |

## Outputs

| Name                | Description                                   |
|---------------------|-----------------------------------------------|
| service_name        | The name of the ECS service                   |
| service_arn         | The ARN of the ECS service                    |
| ...                 | Additional outputs as needed                  |

## Example

```hcl
module "ecs_service" {
  source = "../modules/ecs-service"

  cluster_name    = "my-cluster"
  task_definition = module.ecs_task_definition.task_definition_arn
  desired_count   = 2
}
```

## Notes

- Ensure that the ECS cluster and task definition are created before using this module.
- This module assumes that an ALB is set up and configured to route traffic to the ECS service.