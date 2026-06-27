variable "db_instance_class" {
  description = "The instance type of the RDS PostgreSQL database."
  type        = string
  default     = "db.t3.micro"
}

variable "db_name" {
  description = "The name of the database to create."
  type        = string
  default     = "mydatabase"
}

variable "db_username" {
  description = "The username for the database."
  type        = string
}

variable "db_password" {
  description = "The password for the database."
  type        = string
  sensitive   = true
}

variable "db_allocated_storage" {
  description = "The allocated storage size for the database (in GB)."
  type        = number
  default     = 20
}

variable "db_subnet_group_name" {
  description = "The name of the DB subnet group."
  type        = string
}

variable "db_parameter_group_name" {
  description = "The name of the DB parameter group."
  type        = string
}

variable "vpc_security_group_ids" {
  description = "The VPC security group IDs to associate with the RDS instance."
  type        = list(string)
}

variable "multi_az" {
  description = "Whether to create a multi-AZ RDS instance."
  type        = bool
  default     = false
}

variable "backup_retention_period" {
  description = "The number of days to retain backups for."
  type        = number
  default     = 7
}