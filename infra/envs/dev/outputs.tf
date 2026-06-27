output "ecr_repository_url" {
  value = module.ecr.repository_url
}

output "ecs_cluster_name" {
  value = module.ecs_cluster.cluster_name
}

output "ecs_service_name" {
  value = module.ecs_service.service_name
}

output "rds_endpoint" {
  value = module.rds_postgres.endpoint
}

output "redis_endpoint" {
  value = module.redis.endpoint
}

output "alb_dns_name" {
  value = module.alb.dns_name
}

output "s3_bucket_name" {
  value = module.s3.bucket_name
}

output "iam_role_arn" {
  value = module.iam.role_arn
}

output "secrets_manager_secret_arn" {
  value = module.secrets.secret_arn
}