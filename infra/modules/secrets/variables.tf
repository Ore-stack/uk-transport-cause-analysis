variable "secret_name" {
  description = "The name of the secret to be created in AWS Secrets Manager."
  type        = string
}

variable "secret_value" {
  description = "The value of the secret to be stored in AWS Secrets Manager."
  type        = string
}

variable "description" {
  description = "A description of the secret."
  type        = string
  default     = "This secret is used for application configuration."
}

variable "tags" {
  description = "A map of tags to assign to the secret."
  type        = map(string)
  default     = {}
}