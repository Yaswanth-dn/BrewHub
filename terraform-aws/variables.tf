variable "aws_region" {
  type    = string
  default = "ap-south-1"
}

variable "ami_id" {
  description = "Ubuntu 24.04 AMI ID"
  type        = string
}

variable "instance_type" {
  type    = string
  default = "m7i-flex.large"
}

variable "key_name" {
  type = string
}

variable "project_name" {
  type    = string
  default = "BrewHub"
}

variable "ssh_cidr" {
  type    = string
  default = "YOUR_PUBLIC_IP/32"
}