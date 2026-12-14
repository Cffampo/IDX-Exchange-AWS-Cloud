resource "aws_ecs_service" "propertylite" {
  name            = "${var.project_name}-service"
  cluster         = aws_ecs_cluster.propertylite.id
  task_definition = aws_ecs_task_definition.propertylite.arn
  desired_count   = 1
  launch_type     = "FARGATE"

  platform_version = "LATEST"

  deployment_controller {
    type = "CODE_DEPLOY"
  }

  network_configuration {
    subnets          = module.vpc.private_subnets
    security_groups  = [aws_security_group.ecs.id]
    assign_public_ip = false
  }

  load_balancer {
    target_group_arn = aws_lb_target_group.blue.arn
    container_name   = "propertylite"
    container_port   = 8080
  }

  health_check_grace_period_seconds = 60

  tags = {
    Project     = var.project_name
    Environment = var.environment
  }

  depends_on = [
    aws_lb_listener.http,
    aws_iam_role_policy_attachment.ecs_execution
  ]
  lifecycle {
    ignore_changes = [
      task_definition,
      load_balancer
    ]
  }
}
