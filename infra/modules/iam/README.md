# IAM Module Documentation

This module is responsible for managing AWS Identity and Access Management (IAM) resources, including roles, policies, and users. It provides a way to define and manage permissions for AWS services and resources securely.

## Usage

To use this module, include it in your Terraform configuration as follows:

```hcl
module "iam" {
  source = "../modules/iam"

  # Define your variables here
  # example_variable = "value"
}
```

## Inputs

This module accepts the following input variables:

- `example_variable`: Description of the variable (type: string).

## Outputs

This module will output the following values:

- `iam_role_arn`: The ARN of the IAM role created by this module.
- `iam_policy_arn`: The ARN of the IAM policy created by this module.

## Best Practices

- Use least privilege principle when defining IAM policies.
- Regularly review IAM roles and policies to ensure they meet current security requirements.
- Consider using AWS Managed Policies where applicable to simplify management.

## Example

Here is an example of how to define an IAM role and attach a policy using this module:

```hcl
resource "aws_iam_role" "example" {
  name               = "example-role"
  assume_role_policy = data.aws_iam_policy_document.assume_role_policy.json
}

resource "aws_iam_policy" "example" {
  name        = "example-policy"
  description = "An example policy"
  policy      = data.aws_iam_policy_document.example_policy.json
}
```

## Additional Resources

- [AWS IAM Documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html)
- [Terraform AWS Provider Documentation](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)

This README provides a basic overview of the IAM module. For more detailed information, refer to the specific Terraform files within this module.