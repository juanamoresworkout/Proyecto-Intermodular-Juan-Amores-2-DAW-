terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

variable "ip_publica_ssh" {
  description = "Tu IPv4 p?blica actual (la de tu conexi?n a Internet, sin /32)"
  type        = string
  validation {
    condition     = can(cidrnetmask("${var.ip_publica_ssh}/32"))
    error_message = "Introduce una direcci?n IPv4 sin /32."
  }
}

data "aws_vpc" "lab" {
  default = true
}

data "aws_subnets" "lab" {
  filter {
    name   = "vpc-id"
    values = [data.aws_vpc.lab.id]
  }
  filter {
    name   = "default-for-az"
    values = ["true"]
  }
}

data "aws_ssm_parameter" "ubuntu" {
  name = "/aws/service/canonical/ubuntu/server/noble/stable/current/amd64/hvm/ebs-gp3/ami-id"
}

resource "aws_security_group" "proyecto" {
  name_prefix = "proyecto-intermodular-"
  vpc_id      = data.aws_vpc.lab.id

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["${var.ip_publica_ssh}/32"]
  }

  dynamic "ingress" {
    for_each = [80, 443]
    content {
      from_port   = ingress.value
      to_port     = ingress.value
      protocol    = "tcp"
      cidr_blocks = ["0.0.0.0/0"]
    }
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_instance" "proyecto" {
  ami                         = data.aws_ssm_parameter.ubuntu.value
  instance_type               = "t3.micro"
  key_name                    = "vockey"
  subnet_id                   = sort(data.aws_subnets.lab.ids)[0]
  associate_public_ip_address = true
  vpc_security_group_ids      = [aws_security_group.proyecto.id]

  metadata_options {
    http_tokens = "required"
  }

  tags = {
    Name = "vm-proyecto-intermodular"
  }
}

output "ipv4_publica" {
  value = aws_instance.proyecto.public_ip
}
