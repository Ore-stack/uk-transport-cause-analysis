resource "aws_lb_target_group" "this" {
  name     = var.target_group_name
  port     = var.port
  protocol = var.protocol
  vpc_id   = var.vpc_id

  health_check {
    path                = var.health_check_path
    interval            = var.health_check_interval
    timeout             = var.health_check_timeout
    healthy_threshold  = var.healthy_threshold
    unhealthy_threshold = var.unhealthy_threshold
  }

  tags = var.tags
}

resource "aws_lb_target_group_attachment" "this" {
  count          = var.target_group_attachment_count
  target_group_arn = aws_lb_target_group.this.arn
  target_id      = var.target_ids[count.index]
  port           = var.port
}