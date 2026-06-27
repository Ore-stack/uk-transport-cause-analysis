# Terraform AWS Starter Project

This project provides a starter template for deploying infrastructure on AWS using Terraform. It follows best practices for AWS Solutions Architect Associate and AWS DevOps Professional certifications.

## Project Structure

- **envs/dev/**: Contains environment-specific Terraform configurations for the development environment.
  - **versions.tf**: Specifies the required Terraform and provider versions.
  - **backend.tf**: Configures the backend for storing the Terraform state.
  - **variables.tf**: Declares input variables for the development environment.
  - **terraform.tfvars.example**: Example values for the input variables.
  - **outputs.tf**: Defines output values after infrastructure creation.
  - **main.tf**: Main entry point for the Terraform configuration.

- **modules/**: Contains reusable Terraform modules for various AWS services.
  - **network/**: Network infrastructure including VPC and subnets.
  - **security/**: Security groups and network ACLs.
  - **ecr/**: Elastic Container Registry resources.
  - **ecs-cluster/**: ECS cluster resources.
  - **ecs-service/**: ECS service resources.
  - **rds-postgres/**: RDS PostgreSQL database resources.
  - **redis/**: ElastiCache Redis resources.
  - **alb/**: Application Load Balancer resources.
  - **s3/**: S3 bucket resources.
  - **iam/**: IAM roles and policies.
  - **secrets/**: AWS Secrets Manager resources.

## Setup Instructions

1. **Install Terraform**: Ensure you have Terraform installed on your machine. You can download it from [terraform.io](https://www.terraform.io/downloads.html).

2. **Configure AWS Credentials**: Set up your AWS credentials using the AWS CLI or by creating a `~/.aws/credentials` file.

3. **Initialize Terraform**: Navigate to the `envs/dev` directory and run:
   ```
   terraform init
   ```

4. **Review and Customize Variables**: Edit the `terraform.tfvars.example` file to set your desired values for the variables.

5. **Plan the Deployment**: Run the following command to see what resources will be created:
   ```
   terraform plan
   ```

6. **Apply the Configuration**: Deploy the infrastructure by running:
   ```
   terraform apply
   ```

## Usage

This project is designed to be a starting point for deploying AWS infrastructure using Terraform. You can extend and modify the modules as needed to fit your specific requirements.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.