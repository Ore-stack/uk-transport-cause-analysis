resource "aws_db_instance" "postgres" {
  identifier              = var.db_identifier
  engine                 = "postgres"
  engine_version         = var.engine_version
  instance_class         = var.instance_class
  allocated_storage       = var.allocated_storage
  storage_type           = var.storage_type
  username               = var.username
  password               = var.password
  db_name                = var.db_name
  port                   = var.port
  publicly_accessible     = var.publicly_accessible
  skip_final_snapshot    = var.skip_final_snapshot

  vpc_security_group_ids = [var.security_group_id]
  db_subnet_group_name   = aws_db_subnet_group.default.name
  parameter_group_name   = aws_db_parameter_group.default.name

  tags = var.tags
}

resource "aws_db_subnet_group" "default" {
  name       = "${var.db_identifier}-subnet-group"
  subnet_ids = var.subnet_ids

  tags = {
    Name = "${var.db_identifier}-subnet-group"
  }
}

resource "aws_db_parameter_group" "default" {
  name   = "${var.db_identifier}-parameter-group"
  family = "postgres12"  # Adjust based on the engine version

  parameter {
    name  = "max_connections"
    value = var.max_connections
  }

  tags = {
    Name = "${var.db_identifier}-parameter-group"
  }
}