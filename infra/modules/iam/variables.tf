variable "iam_role_name" {
  description = "The name of the IAM role to create."
  type        = string
}

variable "iam_policy_name" {
  description = "The name of the IAM policy to create."
  type        = string
}

variable "iam_policy_document" {
  description = "The JSON policy document for the IAM policy."
  type        = string
}

variable "assume_role_policy" {
  description = "The JSON policy document that grants an entity permission to assume the role."
  type        = string
}

variable "tags" {
  description = "A map of tags to assign to the IAM resources."
  type        = map(string)
  default     = {}
}