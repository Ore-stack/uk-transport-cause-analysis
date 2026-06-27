#!/bin/bash

# Navigate to the Terraform environment directory
cd "$(dirname "$0")/../.."

# Initialize Terraform
terraform init

# Validate the Terraform configuration
terraform validate

# Plan the deployment
terraform plan

# Apply the deployment
terraform apply -auto-approve

# Output the results
terraform output