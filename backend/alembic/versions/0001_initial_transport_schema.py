"""Create initial transport analysis schema.

Revision ID: 0001_initial_transport_schema
Revises:
Create Date: 2026-06-10 00:00:00 UTC
"""

from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa

revision: str = "0001_initial_transport_schema"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "sources",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(length=120), nullable=False),
        sa.Column("source_type", sa.String(length=50), nullable=False),
        sa.Column("base_url", sa.String(length=500), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.UniqueConstraint("name", name="uq_sources_name"),
    )
    op.create_index("ix_sources_name", "sources", ["name"])

    op.create_table(
        "transport_incidents",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("source_id", sa.Integer(), sa.ForeignKey("sources.id", ondelete="SET NULL"), nullable=True),
        sa.Column("external_id", sa.String(length=120), nullable=True),
        sa.Column("mode", sa.String(length=50), nullable=False),
        sa.Column("location", sa.String(length=250), nullable=False),
        sa.Column("severity", sa.String(length=50), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("observed_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.UniqueConstraint("external_id", name="uq_transport_incidents_external_id"),
    )
    op.create_index("ix_transport_incidents_external_id", "transport_incidents", ["external_id"])
    op.create_index("ix_transport_incidents_location", "transport_incidents", ["location"])
    op.create_index("ix_transport_incidents_mode", "transport_incidents", ["mode"])
    op.create_index("ix_transport_incidents_observed_at", "transport_incidents", ["observed_at"])
    op.create_index("ix_transport_incidents_severity", "transport_incidents", ["severity"])

    op.create_table(
        "weather_observations",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("location", sa.String(length=250), nullable=False),
        sa.Column("condition", sa.String(length=100), nullable=True),
        sa.Column("temperature_c", sa.Float(), nullable=True),
        sa.Column("wind_speed_mph", sa.Float(), nullable=True),
        sa.Column("observed_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )
    op.create_index("ix_weather_observations_location", "weather_observations", ["location"])
    op.create_index("ix_weather_observations_observed_at", "weather_observations", ["observed_at"])

    op.create_table(
        "roadworks",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("external_id", sa.String(length=120), nullable=True),
        sa.Column("authority", sa.String(length=120), nullable=True),
        sa.Column("road", sa.String(length=80), nullable=False),
        sa.Column("location", sa.String(length=250), nullable=True),
        sa.Column("status", sa.String(length=50), nullable=False),
        sa.Column("impact", sa.Text(), nullable=True),
        sa.Column("starts_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("ends_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.UniqueConstraint("external_id", name="uq_roadworks_external_id"),
    )
    op.create_index("ix_roadworks_authority", "roadworks", ["authority"])
    op.create_index("ix_roadworks_external_id", "roadworks", ["external_id"])
    op.create_index("ix_roadworks_road", "roadworks", ["road"])
    op.create_index("ix_roadworks_status", "roadworks", ["status"])

    op.create_table(
        "events",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(length=200), nullable=False),
        sa.Column("event_type", sa.String(length=80), nullable=False),
        sa.Column("location", sa.String(length=250), nullable=True),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("starts_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("ends_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )
    op.create_index("ix_events_event_type", "events", ["event_type"])
    op.create_index("ix_events_location", "events", ["location"])
    op.create_index("ix_events_name", "events", ["name"])
    op.create_index("ix_events_starts_at", "events", ["starts_at"])

    op.create_table(
        "incident_factors",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "incident_id",
            sa.Integer(),
            sa.ForeignKey("transport_incidents.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("factor_type", sa.String(length=80), nullable=False),
        sa.Column("label", sa.String(length=160), nullable=False),
        sa.Column("confidence", sa.Float(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )
    op.create_index("ix_incident_factors_factor_type", "incident_factors", ["factor_type"])
    op.create_index("ix_incident_factors_incident_id", "incident_factors", ["incident_id"])
    op.create_index("ix_incident_factors_label", "incident_factors", ["label"])

    op.create_table(
        "ingestion_jobs",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("source_name", sa.String(length=120), nullable=False),
        sa.Column("status", sa.String(length=50), nullable=False),
        sa.Column("records_seen", sa.Integer(), server_default="0", nullable=False),
        sa.Column("records_written", sa.Integer(), server_default="0", nullable=False),
        sa.Column("error_message", sa.Text(), nullable=True),
        sa.Column("started_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column("finished_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.create_index("ix_ingestion_jobs_source_name", "ingestion_jobs", ["source_name"])
    op.create_index("ix_ingestion_jobs_status", "ingestion_jobs", ["status"])


def downgrade() -> None:
    op.drop_index("ix_ingestion_jobs_status", table_name="ingestion_jobs")
    op.drop_index("ix_ingestion_jobs_source_name", table_name="ingestion_jobs")
    op.drop_table("ingestion_jobs")

    op.drop_index("ix_incident_factors_label", table_name="incident_factors")
    op.drop_index("ix_incident_factors_incident_id", table_name="incident_factors")
    op.drop_index("ix_incident_factors_factor_type", table_name="incident_factors")
    op.drop_table("incident_factors")

    op.drop_index("ix_events_starts_at", table_name="events")
    op.drop_index("ix_events_name", table_name="events")
    op.drop_index("ix_events_location", table_name="events")
    op.drop_index("ix_events_event_type", table_name="events")
    op.drop_table("events")

    op.drop_index("ix_roadworks_status", table_name="roadworks")
    op.drop_index("ix_roadworks_road", table_name="roadworks")
    op.drop_index("ix_roadworks_external_id", table_name="roadworks")
    op.drop_index("ix_roadworks_authority", table_name="roadworks")
    op.drop_table("roadworks")

    op.drop_index("ix_weather_observations_observed_at", table_name="weather_observations")
    op.drop_index("ix_weather_observations_location", table_name="weather_observations")
    op.drop_table("weather_observations")

    op.drop_index("ix_transport_incidents_severity", table_name="transport_incidents")
    op.drop_index("ix_transport_incidents_observed_at", table_name="transport_incidents")
    op.drop_index("ix_transport_incidents_mode", table_name="transport_incidents")
    op.drop_index("ix_transport_incidents_location", table_name="transport_incidents")
    op.drop_index("ix_transport_incidents_external_id", table_name="transport_incidents")
    op.drop_table("transport_incidents")

    op.drop_index("ix_sources_name", table_name="sources")
    op.drop_table("sources")
