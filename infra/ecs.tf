data "aws_region" "current" {}

# Default VPC keeps it simple and cheap: no load balancer, no NAT gateway.
data "aws_vpc" "default" {
  default = true
}

data "aws_subnets" "default" {
  filter {
    name   = "vpc-id"
    values = [data.aws_vpc.default.id]
  }
}

# Firewall: port 8000 only from your IP. Outbound HTTPS only, to pull the image and send logs.
resource "aws_security_group" "app" {
  name        = "securenotes"
  description = "SecureNotes: app port from one IP only"
  vpc_id      = data.aws_vpc.default.id

  ingress {
    description = "App port from allowed IP"
    from_port   = 8000
    to_port     = 8000
    protocol    = "tcp"
    cidr_blocks = [var.allowed_cidr]
  }

  egress {
    description = "HTTPS out for ECR and CloudWatch"
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

# Container logs, kept for 7 days.
resource "aws_cloudwatch_log_group" "app" {
  name              = "/ecs/securenotes"
  retention_in_days = 7
}

resource "aws_ecs_cluster" "main" {
  name = "securenotes"
  setting {
    name  = "containerInsights"
    value = "enabled" # metrics for monitoring
  }
}

# Task definition: what to run and how to lock it down.
resource "aws_ecs_task_definition" "app" {
  family                   = "securenotes"
  requires_compatibilities = ["FARGATE"]
  network_mode             = "awsvpc"
  cpu                      = "256" # smallest size: 0.25 vCPU
  memory                   = "512"
  execution_role_arn       = aws_iam_role.execution.arn

  container_definitions = jsonencode([{
    name      = "securenotes"
    image     = "${aws_ecr_repository.app.repository_url}:v5"
    essential = true
    # DOCUMENTED EXCEPTION: read-only root filesystem is off because SQLite must write
    # its database file. Still mitigated by: non-root user, IP-restricted security group,
    # no secrets in the image. Production fix: move data to RDS/DynamoDB and set this to true.
    readonlyRootFilesystem = false
    portMappings           = [{ containerPort = 8000, protocol = "tcp" }]
    environment            = [{ name = "DATABASE_PATH", value = "/app/data/notes.db" }]
    logConfiguration = {
      logDriver = "awslogs"
      options = {
        awslogs-group         = aws_cloudwatch_log_group.app.name
        awslogs-region        = data.aws_region.current.name
        awslogs-stream-prefix = "app"
      }
    }
  }])
}

# Service: keeps 1 copy of the task running and restarts it if it crashes.
resource "aws_ecs_service" "app" {
  name            = "securenotes"
  cluster         = aws_ecs_cluster.main.id
  task_definition = aws_ecs_task_definition.app.arn
  launch_type     = "FARGATE"
  desired_count   = 1

  network_configuration {
    subnets          = data.aws_subnets.default.ids
    security_groups  = [aws_security_group.app.id]
    assign_public_ip = true
  }
}
