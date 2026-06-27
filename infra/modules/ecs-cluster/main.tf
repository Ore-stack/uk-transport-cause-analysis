resource "aws_ecs_cluster" "this" {
  name = var.cluster_name

  tags = {
    Name = var.cluster_name
  }
}

resource "aws_ecs_capacity_provider" "this" {
  name = "${var.cluster_name}-capacity-provider"

  auto_scaling_group_provider {
    auto_scaling_group_arn = aws_autoscaling_group.this.arn

    managed_termination_protection = "ENABLED"

    health_check_grace_period_seconds = 300

    scaling_policy {
      name = "scale-up"
      policy_type = "StepScaling"
      step_scaling_policy_configuration {
        adjustment_type = "ChangeInCapacity"
        step_adjustment {
          scaling_adjustment = 1
          metric_interval_lower_bound = 0
        }
        cooldown = 300
      }
    }

    scaling_policy {
      name = "scale-down"
      policy_type = "StepScaling"
      step_scaling_policy_configuration {
        adjustment_type = "ChangeInCapacity"
        step_adjustment {
          scaling_adjustment = -1
          metric_interval_upper_bound = 0
        }
        cooldown = 300
      }
    }
  }
}

output "cluster_id" {
  value = aws_ecs_cluster.this.id
}

output "cluster_name" {
  value = aws_ecs_cluster.this.name
}