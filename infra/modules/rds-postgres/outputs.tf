output "db_instance_endpoint" {
  value = aws_db_instance.postgres_instance.endpoint
}

output "db_instance_id" {
  value = aws_db_instance.postgres_instance.id
}

output "db_instance_port" {
  value = aws_db_instance.postgres_instance.port
}

output "db_instance_username" {
  value = aws_db_instance.postgres_instance.username
}

output "db_instance_password" {
  value = aws_secretsmanager_secret.postgres_secret.secret_string
}