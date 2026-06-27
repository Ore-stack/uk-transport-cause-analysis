variable "vpc_id" {
  description = "The ID of the VPC where the security group will be created."
  type        = string
}

variable "allowed_cidrs" {
  description = "List of CIDR blocks that are allowed to access the resources."
  type        = list(string)
}

variable "instance_port" {
  description = "The port on which the instances will listen."
  type        = number
  default     = 80
}

variable "security_group_name" {
  description = "The name of the security group."
  type        = string
}

variable "tags" {
  description = "A map of tags to assign to the security group."
  type        = map(string)
  default     = {}
}