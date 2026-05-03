# infra/terraform/main.tf

terraform {
  required_version = ">= 1.5.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

# --- Variables ---
variable "aws_region" {
  type    = string
  default = "us-east-1"
}

# --- ECR Repository ---
resource "aws_ecr_repository" "api_repo" {
  name = "agentic-graph-rag-api"
}

resource "aws_ecr_repository" "worker_repo" {
  name = "agentic-graph-rag-worker"
}

resource "aws_ecr_repository" "ingestion_repo" {
  name = "agentic-graph-rag-ingestion"
}

# --- ECS Cluster ---
resource "aws_ecs_cluster" "cluster" {
  name = "agentic-graph-rag-cluster"
}

# NOTE:
# Full ECS service/task definitions omitted intentionally.
# This file provides minimal infra skeleton.