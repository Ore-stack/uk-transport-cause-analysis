# Application Load Balancer (ALB) Module

This module provisions an Application Load Balancer (ALB) in AWS using Terraform. The ALB is designed to distribute incoming application traffic across multiple targets, such as EC2 instances, containers, and IP addresses, ensuring high availability and fault tolerance.

## Usage

To use this module, include it in your Terraform configuration as follows:

```hcl
module "alb" {
  source = "../modules/alb"

  # Required variables
  name                = "my-alb"
  vpc_id              = module.network.vpc_id
  subnet_ids          = module.network.public_subnets
  security_group_ids  = [module.security.alb_sg_id]

  # Optional variables
  enable_deletion_protection = false
}
```

## Inputs

| Name                        | Description                                   | Type   | Default | Required |
|-----------------------------|-----------------------------------------------|--------|---------|:--------:|
| name                        | The name of the ALB.                         | string | n/a     |   yes    |
| vpc_id                      | The VPC ID where the ALB will be created.   | string | n/a     |   yes    |
| subnet_ids                  | List of subnet IDs for the ALB.              | list   | n/a     |   yes    |
| security_group_ids          | List of security group IDs for the ALB.      | list   | n/a     |   yes    |
| enable_deletion_protection  | Enable deletion protection for the ALB.      | bool   | false   |    no    |

## Outputs

| Name                | Description                                   |
|---------------------|-----------------------------------------------|
| alb_arn             | The ARN of the ALB.                          |
| alb_dns_name        | The DNS name of the ALB.                     |
| alb_id              | The ID of the ALB.                           |

## Example

```hcl
module "my_alb" {
  source = "./modules/alb"

  name                = "my-app-alb"
  vpc_id              = "vpc-12345678"
  subnet_ids          = ["subnet-12345678", "subnet-87654321"]
  security_group_ids  = ["sg-12345678"]
}
```

## Notes

- Ensure that the specified subnets are public subnets for the ALB to function correctly.
- The security group should allow inbound traffic on the necessary ports (e.g., HTTP, HTTPS).
- This module can be extended to include listeners and target groups as needed.