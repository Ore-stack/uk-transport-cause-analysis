variable "ecr_repository_name" {
  description = "The name of the ECR repository."
  type        = string
}

variable "ecr_image_tag" {
  description = "The tag for the Docker image to be pushed to ECR."
  type        = string
  default     = "latest"
}

variable "ecr_lifecycle_policy" {
  description = "Lifecycle policy for the ECR repository."
  type        = string
  default     = jsonencode({
    rules = [
      {
        rulePriority = 1
        selectionTag = {
          tagStatus = "any"
        }
        action = {
          type = "expire"
          countType = "imageCountMoreThan"
          countNumber = 10
        }
      }
    ]
  })
}