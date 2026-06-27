resource "aws_vpc" "main" {
  cidr_block = var.vpc_cidr
  enable_dns_support = true
  enable_dns_hostnames = true
}

resource "aws_subnet" "public" {
  count = var.public_subnet_count
  vpc_id = aws_vpc.main.id
  cidr_block = element(var.public_subnet_cidrs, count.index)
  availability_zone = element(var.availability_zones, count.index)
  map_public_ip_on_launch = true
}

resource "aws_subnet" "private" {
  count = var.private_subnet_count
  vpc_id = aws_vpc.main.id
  cidr_block = element(var.private_subnet_cidrs, count.index)
  availability_zone = element(var.availability_zones, count.index)
}

resource "aws_security_group" "ecs" {
  vpc_id = aws_vpc.main.id
  name = "ecs_security_group"
  description = "Allow traffic for ECS services"

  ingress {
    from_port   = 0
    to_port     = 65535
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

module "network" {
  source = "../modules/network"

  vpc_cidr = var.vpc_cidr
  public_subnet_cidrs = var.public_subnet_cidrs
  private_subnet_cidrs = var.private_subnet_cidrs
  public_subnet_count = var.public_subnet_count
  private_subnet_count = var.private_subnet_count
  availability_zones = var.availability_zones
}

module "ecr" {
  source = "../modules/ecr"
}

module "ecs_cluster" {
  source = "../modules/ecs-cluster"
}

module "rds_postgres" {
  source = "../modules/rds-postgres"
}

module "redis" {
  source = "../modules/redis"
}

module "alb" {
  source = "../modules/alb"
}

module "s3" {
  source = "../modules/s3"
}

module "iam" {
  source = "../modules/iam"
}

module "secrets" {
  source = "../modules/secrets"
}