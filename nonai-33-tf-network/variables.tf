variable "aws_region" {
  description = "Deployment region."
  type        = string
  default     = "us-east-1"
}

variable "vpc_cidr" {
  description = "CIDR block for the VPC."
  type        = string
  default     = "10.0.0.0/16"
}

variable "db_username" {
  description = "Master database username."
  type        = string
  default     = "acme_admin"
}

variable "db_password" {
  description = "Master database password."
  type        = string
  sensitive   = true
}
