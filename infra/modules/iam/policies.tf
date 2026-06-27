resource "aws_iam_policy" "ecs_task_execution_policy" {
  name        = "EcsTaskExecutionPolicy"
  description = "IAM policy for ECS task execution role"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "ecr:GetAuthorizationToken",
          "ecr:BatchCheckLayerAvailability",
          "ecr:GetDownloadUrlForLayer",
          "ecr:BatchGetImage",
          "logs:CreateLogStream",
          "logs:PutLogEvents",
          "s3:GetObject",
          "s3:PutObject"
        ]
        Resource = "*"
      }
    ]
  })
}

resource "aws_iam_policy" "ecs_service_policy" {
  name        = "EcsServicePolicy"
  description = "IAM policy for ECS service role"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "ecs:CreateService",
          "ecs:UpdateService",
          "ecs:DeleteService",
          "ecs:DescribeServices",
          "ecs:ListTasks",
          "ecs:DescribeTasks",
          "ecs:UpdateTaskSet",
          "ecs:CreateTaskSet",
          "ecs:DeleteTaskSet"
        ]
        Resource = "*"
      }
    ]
  })
}

resource "aws_iam_policy" "rds_access_policy" {
  name        = "RdsAccessPolicy"
  description = "IAM policy for RDS access"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "rds:DescribeDBInstances",
          "rds:Connect"
        ]
        Resource = "*"
      }
    ]
  })
}

resource "aws_iam_policy" "redis_access_policy" {
  name        = "RedisAccessPolicy"
  description = "IAM policy for ElastiCache Redis access"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "elasticache:DescribeCacheClusters",
          "elasticache:Connect"
        ]
        Resource = "*"
      }
    ]
  })
}