"""Add route_name to transport incidents.

Revision ID: 0002_add_incident_route_name
Revises: 0001_initial_transport_schema
Create Date: 2026-06-10 00:00:00 UTC
"""

from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa

revision: str = "0002_add_incident_route_name"
down_revision: str | None = "0001_initial_transport_schema"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "transport_incidents",
        sa.Column("route_name", sa.String(length=120), nullable=True),
    )
    op.create_index(
        "ix_transport_incidents_route_name",
        "transport_incidents",
        ["route_name"],
    )


def downgrade() -> None:
    op.drop_index("ix_transport_incidents_route_name", table_name="transport_incidents")
    op.drop_column("transport_incidents", "route_name")
