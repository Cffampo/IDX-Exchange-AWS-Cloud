variable "aws_region" {
  description = "AWS deployment region"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Project name used for resource naming"
  type        = string
  default     = "propertylite-capstone"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "capstone"
}

variable "vpc_cidr" {
  description = "CIDR range for the project VPC"
  type        = string
  default     = "10.1.0.0/16"
}
