terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "us-west-2"
}

provider "google" {
  project = "acme-ml-platform"
  region  = "us-central1"
}

# Audit logging for every Bedrock model invocation.
resource "aws_cloudwatch_log_group" "bedrock_audit" {
  name              = "/aws/bedrock/ai-06-tf-bedrock-vertex"
  retention_in_days = 90
}

data "aws_iam_policy_document" "bedrock_assume" {
  statement {
    actions = ["sts:AssumeRole"]
    principals {
      type        = "Service"
      identifiers = ["bedrock.amazonaws.com"]
    }
  }
}

resource "aws_iam_role" "bedrock_logging" {
  name               = "ai-06-tf-bedrock-vertex-bedrock-log-role"
  assume_role_policy = data.aws_iam_policy_document.bedrock_assume.json
}

resource "aws_bedrock_model_invocation_logging_configuration" "audit" {
  logging_config {
    cloud_watch_config {
      group_name = aws_cloudwatch_log_group.bedrock_audit.name
      role_arn   = aws_iam_role.bedrock_logging.arn
    }
  }
}

# Cross-cloud Vertex AI inference endpoint for comparison traffic.
resource "google_vertex_ai_endpoint" "inference" {
  display_name = "ai-06-tf-bedrock-vertex-endpoint"
  description  = "Shared inference endpoint for evaluation traffic"
  location     = "us-central1"
}
