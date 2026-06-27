resource "aws_elasticache_cluster" "redis" {
  cluster_id           = var.cluster_id
  engine              = "redis"
  node_type           = var.node_type
  number_of_nodes     = var.number_of_nodes
  parameter_group_name = var.parameter_group_name
  port                = var.port
  subnet_group_name   = var.subnet_group_name
  security_group_ids  = var.security_group_ids

  tags = var.tags
}

output "redis_endpoint" {
  value = aws_elasticache_cluster.redis.configuration_endpoint
}

output "redis_primary_endpoint" {
  value = aws_elasticache_cluster.redis.primary_endpoint
}