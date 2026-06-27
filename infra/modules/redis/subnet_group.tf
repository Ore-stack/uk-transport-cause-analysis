resource "aws_elasticache_subnet_group" "redis_subnet_group" {
  name       = var.redis_subnet_group_name
  subnet_ids = var.redis_subnet_ids

  tags = {
    Name = var.redis_subnet_group_name
  }
}