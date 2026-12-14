resource "aws_dynamodb_table" "properties" {
  name         = "Properties"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "L_ListingID"

  attribute {
    name = "L_ListingID"
    type = "S"
  }

  tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "Terraform"
  }
}

locals {
  sample_properties = {
    R100234 = {
      city   = "Sacramento"
      beds   = "3"
      baths  = "2.0"
      sqft   = "1450"
      price  = "450000"
      status = "Active"
    }
    R100235 = {
      city   = "Fresno"
      beds   = "4"
      baths  = "2.5"
      sqft   = "1900"
      price  = "395000"
      status = "Active"
    }
    R100236 = {
      city   = "Sacramento"
      beds   = "2"
      baths  = "1.0"
      sqft   = "900"
      price  = "299000"
      status = "Pending"
    }
  }
}

resource "aws_dynamodb_table_item" "sample_properties" {
  for_each   = local.sample_properties
  table_name = aws_dynamodb_table.properties.name
  hash_key   = aws_dynamodb_table.properties.hash_key

  item = jsonencode({
    L_ListingID   = { S = each.key }
    L_City        = { S = each.value.city }
    L_Keyword2    = { S = each.value.beds }
    LM_Dec_3      = { N = each.value.baths }
    LM_Int2_3     = { N = each.value.sqft }
    L_SystemPrice = { N = each.value.price }
    L_Status      = { S = each.value.status }
  })
}
