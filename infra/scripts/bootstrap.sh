#!/bin/bash

# Bootstrap script for setting up the environment

# Update package list and install necessary tools
apk update && apk add --no-cache bash curl jq

# Set up AWS CLI
echo "Configuring AWS CLI..."
aws configure set region us-east-1
aws configure set output json

# Create S3 bucket for Terraform state
BUCKET_NAME="terraform-state-$(date +%s)"
aws s3api create-bucket --bucket $BUCKET_NAME --region us-east-1 --create-bucket-configuration LocationConstraint=us-east-1

# Enable versioning on the S3 bucket
aws s3api put-bucket-versioning --bucket $BUCKET_NAME --versioning-configuration Status=Enabled

# Create DynamoDB table for state locking
aws dynamodb create-table --table-name terraform-locks \
    --attribute-definitions AttributeName=LockID,AttributeType=S \
    --key-schema AttributeName=LockID,KeyType=HASH \
    --provisioned-throughput ReadCapacityUnits=1,WriteCapacityUnits=1

echo "Bootstrap completed. S3 bucket and DynamoDB table created."