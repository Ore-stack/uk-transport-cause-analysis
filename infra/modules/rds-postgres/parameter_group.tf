resource "aws_db_parameter_group" "this" {
  name        = "${var.name}-parameter-group"
  family      = "postgres12"
  description = "Parameter group for RDS PostgreSQL instance"

  parameter {
    name  = "max_connections"
    value = var.max_connections
  }

  parameter {
    name  = "shared_buffers"
    value = var.shared_buffers
  }

  parameter {
    name  = "work_mem"
    value = var.work_mem
  }

  parameter {
    name  = "maintenance_work_mem"
    value = var.maintenance_work_mem
  }

  parameter {
    name  = "effective_cache_size"
    value = var.effective_cache_size
  }

  tags = var.tags
}