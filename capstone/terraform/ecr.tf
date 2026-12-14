resource "aws_ecr_repository" "propertylite" {
  name                 = "propertylite-capstone"
  image_tag_mutability = "IMMUTABLE"

  image_scanning_configuration {
    scan_on_push = true
  }

  tags = {
    Project     = var.project_name
    Environment = var.environment
  }
}
