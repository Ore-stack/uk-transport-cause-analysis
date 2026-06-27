variable "redis_instance_type" {
  description = "The instance type for the Redis cluster."
  type        = string
  default     = "cache.t3.micro"
}

variable "redis_cluster_size" {
  description = "The number of nodes in the Redis cluster."
  type        = number
  default     = 1
}

variable "redis_engine_version" {
  description = "The Redis engine version."
  type        = string
  default     = "6.x"
}

variable "redis_parameter_group_name" {
  description = "The name of the Redis parameter group."
  type        = string
  default     = "default.redis6.x"
}

variable "redis_subnet_group_name" {
  description = "The name of the subnet group for the Redis cluster."
  type        = string
}

variable "redis_security_group_ids" {
  description = "The security group IDs for the Redis cluster."
  type        = list(string)
}

variable "redis_replication_group_id" {
  description = "The replication group ID for the Redis cluster."
  type        = string
  default     = ""
}