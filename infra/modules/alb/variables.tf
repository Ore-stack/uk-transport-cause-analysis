variable "alb_name" {
  description = "The name of the Application Load Balancer"
  type        = string
}

variable "alb_internal" {
  description = "Whether the ALB is internal or internet-facing"
  type        = bool
  default     = false
}

variable "alb_security_groups" {
  description = "The security groups to associate with the ALB"
  type        = list(string)
}

variable "alb_subnets" {
  description = "The subnets to attach the ALB to"
  type        = list(string)
}

variable "alb_access_logs" {
  description = "Configuration for access logs"
  type        = object({
    enabled = bool
    bucket  = string
    prefix  = string
  })
  default = {
    enabled = false
    bucket  = ""
    prefix  = ""
  }
}

variable "alb_tags" {
  description = "Tags to apply to the ALB"
  type        = map(string)
  default     = {}
}