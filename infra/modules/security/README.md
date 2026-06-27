# Security Module Documentation

This module is responsible for managing security-related resources in the AWS infrastructure. It primarily focuses on creating and configuring security groups and network ACLs to ensure that the resources are protected and accessible only as intended.

## Resources Managed

- **Security Groups**: Defines inbound and outbound rules for controlling traffic to and from AWS resources.
- **Network ACLs**: Provides an additional layer of security at the subnet level, allowing or denying traffic based on rules.

## Usage

To use this module, include it in your Terraform configuration as follows:

```hcl
module "security" {
  source = "../modules/security"

  # Add your variable assignments here
}
```

## Inputs

This module accepts the following input variables:

- `vpc_id`: The ID of the VPC where the security groups will be created.
- `allowed_ports`: A list of ports that should be allowed in the security group rules.
- `allowed_ips`: A list of IP addresses that are allowed to access the resources.

## Outputs

The module will output the following values:

- `security_group_ids`: The IDs of the created security groups.
- `network_acl_id`: The ID of the created network ACL.

## Best Practices

- Regularly review and update security group rules to ensure they adhere to the principle of least privilege.
- Use descriptive names for security groups to easily identify their purpose.
- Consider using tags to organize and manage security resources effectively.

## License

This module is open-source and available under the MIT License.