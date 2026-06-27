from datetime import UTC, datetime
from typing import TypedDict

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Incident, IngestionJob


class NormalizedIncident(TypedDict):
    external_id: str
    mode: str
    route_name: str
    location: str
    severity: str
    description: str
    observed_at: datetime


def start_ingestion_job(db: Session, source_name: str) -> IngestionJob:
    job = IngestionJob(
        source_name=source_name,
        status="running",
        records_seen=0,
        records_written=0,
        started_at=datetime.now(UTC),
    )
    db.add(job)
    db.commit()
    db.refresh(job)
    return job


def finish_ingestion_job(
    db: Session,
    job: IngestionJob,
    *,
    status: str,
    records_seen: int,
    records_written: int,
    error_message: str | None = None,
) -> IngestionJob:
    job.status = status
    job.records_seen = records_seen
    job.records_written = records_written
    job.error_message = error_message
    job.finished_at = datetime.now(UTC)
    db.add(job)
    db.commit()
    db.refresh(job)
    return job


def upsert_incidents(
    db: Session,
    *,
    source_id: int,
    incidents: list[NormalizedIncident],
) -> int:
    written = 0

    for payload in incidents:
        existing = db.scalar(
            select(Incident).where(Incident.external_id == payload["external_id"])
        )

        if existing is None:
            db.add(Incident(source_id=source_id, **payload))
            written += 1
            continue

        existing.source_id = source_id
        existing.mode = payload["mode"]
        existing.route_name = payload["route_name"]
        existing.location = payload["location"]
        existing.severity = payload["severity"]
        existing.description = payload["description"]
        existing.observed_at = payload["observed_at"]
        written += 1

    db.commit()
    return written
