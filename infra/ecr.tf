# ------------------------------------------------------------
# KMS key: a customer-managed encryption key.
# ECR uses it to encrypt your Docker images at rest.
# ------------------------------------------------------------
resource "aws_kms_key" "ecr" {
  description         = "Encrypts SecureNotes ECR images"
  enable_key_rotation = true # AWS rotates the key material every year (security best practice)
}

# ------------------------------------------------------------
# ECR repository: a private Docker registry (like Docker Hub, but in your AWS account).
# CI will push the SecureNotes image here, and ECS will pull it from here.
# ------------------------------------------------------------
resource "aws_ecr_repository" "app" {
  name                 = "securenotes" # repository name in AWS
  image_tag_mutability = "IMMUTABLE"   # a tag (e.g. a commit SHA) can never be overwritten, so nobody can swap in a different image
  force_delete         = true          # lets `terraform destroy` delete the repo even if it still holds images (fine for a learning project)

  # Scan every image for known CVEs as soon as it's pushed.
  # This is a second check after Trivy in the pipeline (defence in depth).
  image_scanning_configuration {
    scan_on_push = true
  }

  # Encrypt images with the AWS-managed KMS key for ECR (aws/ecr).
  # The free plan blocked creating our own key; in production we'd use a customer-managed key with rotation.
    encryption_configuration {
    encryption_type = "KMS"
  }
}

# ------------------------------------------------------------
# Lifecycle policy: automatic cleanup.
# Deletes old images so storage costs stay near zero.
# ------------------------------------------------------------
resource "aws_ecr_lifecycle_policy" "app" {
  repository = aws_ecr_repository.app.name # applies to the repo above

  # jsonencode turns this Terraform map into the JSON that AWS expects
  policy = jsonencode({
    rules = [{
      rulePriority = 1
      description  = "Keep only the last 5 images"
      selection = {
        tagStatus   = "any"                # applies to every image, tagged or not
        countType   = "imageCountMoreThan" # trigger when the count goes above...
        countNumber = 5                    # ...5 images
      }
      action = { type = "expire" } # delete the oldest extras
    }]
  })
}

# ------------------------------------------------------------
# Output: printed after `terraform apply`.
# You'll need this URL to tag and push the Docker image.
# ------------------------------------------------------------
output "ecr_repository_url" {
  value = aws_ecr_repository.app.repository_url
}