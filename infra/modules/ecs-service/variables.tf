variable "cluster_name" {
  description = "The name of the ECS cluster"
  type        = string
}

variable "service_name" {
  description = "The name of the ECS service"
  type        = string
}

variable "task_definition" {
  description = "The task definition for the ECS service"
  type        = string
}

variable "desired_count" {
  description = "The desired number of tasks to run"
  type        = number
  default     = 1
}

variable "launch_type" {
  description = "The launch type for the ECS service"
  type        = string
  default     = "FARGATE"
}

variable "network_configuration" {
  description = "The network configuration for the ECS service"
  type        = map(string)
}

variable "load_balancer" {
  description = "The load balancer configuration for the ECS service"
  type        = map(string)
  default     = {}
}

variable "health_check_grace_period_seconds" {
  description = "The period of time, in seconds, that the ECS service should ignore unhealthy Elastic Load Balancing target health checks after a task has first started"
  type        = number
  default     = 60
}