# ElastiCache Redis Module

This module provisions an Amazon ElastiCache Redis cluster within your AWS environment. It is designed to be simple and reusable, allowing you to easily integrate Redis caching into your applications.

## Usage

To use this module, include it in your Terraform configuration as follows:

```hcl
module "redis" {
  source = "../modules/redis"

  # Required variables
  cluster_name = "my-redis-cluster"
  node_type    = "cache.t3.micro"
  num_nodes    = 1
  subnet_ids   = ["subnet-12345678", "subnet-87654321"]

  # Optional variables
  # ...
}
```

## Inputs

| Name          | Description                          | Type   | Default | Required |
|---------------|--------------------------------------|--------|---------|:--------:|
| cluster_name  | The name of the Redis cluster        | string | n/a     |   yes    |
| node_type     | The instance type for the Redis nodes| string | n/a     |   yes    |
| num_nodes     | The number of nodes in the cluster   | number | 1       |   no     |
| subnet_ids    | List of subnet IDs for the cluster   | list   | n/a     |   yes    |

## Outputs

| Name              | Description                          |
|-------------------|--------------------------------------|
| redis_endpoint     | The endpoint of the Redis cluster    |
| redis_port         | The port of the Redis cluster        |

## Requirements

- Terraform 1.0 or later
- AWS Provider

## Example

An example of how to configure the Redis module can be found in the `examples` directory.

## Notes

- Ensure that the specified subnets are in the same VPC.
- Adjust the `node_type` and `num_nodes` according to your application's performance requirements.