# Network Module Documentation

This README file provides information about the Network module used in the Terraform AWS starter project. The Network module is responsible for creating and managing the network infrastructure required for the application.

## Overview

The Network module sets up the following resources:

- Virtual Private Cloud (VPC)
- Public and private subnets
- Route tables and associations
- Internet Gateway
- NAT Gateway (if applicable)

## Usage

To use this module, include it in your Terraform configuration as follows:

```hcl
module "network" {
  source = "../modules/network"

  # Input variables
  vpc_cidr_block = var.vpc_cidr_block
  public_subnet_cidrs = var.public_subnet_cidrs
  private_subnet_cidrs = var.private_subnet_cidrs
  # Add other variables as needed
}
```

## Input Variables

The following input variables are available for this module:

- `vpc_cidr_block`: The CIDR block for the VPC.
- `public_subnet_cidrs`: A list of CIDR blocks for the public subnets.
- `private_subnet_cidrs`: A list of CIDR blocks for the private subnets.

Refer to the `variables.tf` file for more details on each variable.

## Outputs

This module provides the following outputs:

- `vpc_id`: The ID of the created VPC.
- `public_subnet_ids`: A list of IDs of the created public subnets.
- `private_subnet_ids`: A list of IDs of the created private subnets.

Refer to the `outputs.tf` file for more details on each output.

## Example

An example of how to use this module can be found in the `envs/dev/main.tf` file of the project.

## License

This project is licensed under the MIT License. See the LICENSE file for more information.