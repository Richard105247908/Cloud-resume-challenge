variable "aws_region" {
  type    = string
  default = "eu-west-2"
}

variable "environment" {
  type        = string
  description = "Deployment environment (dev or prod)"
}

variable "bucket_name" {
  type        = string
  description = "Globally unique S3 bucket name for the static frontend"
}