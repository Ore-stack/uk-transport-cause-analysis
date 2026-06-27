variable "cluster_name" {
  description = "The name of the ECS cluster"
  type        = string
}

variable "vpc_id" {
  description = "The VPC ID where the ECS cluster will be deployed"
  type        = string
}

variable "subnet_ids" {
  description = "A list of subnet IDs for the ECS cluster"
  type        = list(string)
}

variable "tags" {
  description = "A map of tags to assign to the ECS cluster"
  type        = map(string)
  default     = {}
}