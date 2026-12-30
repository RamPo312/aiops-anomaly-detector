terraform {
  required_version = ">= 1.6"
  required_providers { aws = { source = "hashicorp/aws", version = "~> 5.0" } }
  # backend "s3" { bucket = "CHANGE-ME-tfstate" key = "aiops/terraform.tfstate" region = "us-east-1" dynamodb_table = "tf-lock" encrypt = true }
}
provider "aws" { region = var.region }
module "vpc" { source = "./modules/vpc" name = var.name cidr = var.vpc_cidr azs = var.azs }
module "ecr" { source = "./modules/ecr" name = var.name }
module "eks" { source = "./modules/eks" name = var.name subnet_ids = module.vpc.private_subnet_ids node_instance_type = var.node_instance_type desired_size = var.desired_size }
