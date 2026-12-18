output "vpc_id" {
  description = "Identifier of the created VPC."
  value       = aws_vpc.main.id
}

output "db_endpoint" {
  description = "Connection endpoint of the database instance."
  value       = aws_db_instance.main.endpoint
}
