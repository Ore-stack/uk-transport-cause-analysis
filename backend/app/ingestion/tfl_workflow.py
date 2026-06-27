from sqlalchemy.orm import Session

from app.core.config import settings
from app.ingestion.tfl_adapter import TFL_SOURCE_NAME, fetch_line_status, normalize_line_status
from app.services.ingestion_service import (
    finish_ingestion_job,
    start_ingestion_job,
    upsert_incidents,
)
from app.services.source_service import get_or_create_source


def run_tfl_ingestion(db: Session) -> dict[str, int | str | None]:
    job = start_ingestion_job(db, TFL_SOURCE_NAME)
    records_seen = 0
    records_written = 0

    try:
        source = get_or_create_source(
            db,
            name=TFL_SOURCE_NAME,
            source_type="urban-transport",
            base_url=settings.tfl_base_url,
        )
        db.commit()
        db.refresh(source)

        raw_payload = fetch_line_status()
        incidents = normalize_line_status(raw_payload)
        records_seen = len(incidents)
        records_written = upsert_incidents(
            db,
            source_id=source.id,
            incidents=incidents,
        )

        finish_ingestion_job(
            db,
            job,
            status="succeeded",
            records_seen=records_seen,
            records_written=records_written,
        )

        return {
            "job_id": job.id,
            "source_name": TFL_SOURCE_NAME,
            "status": "succeeded",
            "records_seen": records_seen,
            "records_written": records_written,
            "error_message": None,
        }
    except Exception as exc:
        db.rollback()
        finish_ingestion_job(
            db,
            job,
            status="failed",
            records_seen=records_seen,
            records_written=records_written,
            error_message=str(exc),
        )
        return {
            "job_id": job.id,
            "source_name": TFL_SOURCE_NAME,
            "status": "failed",
            "records_seen": records_seen,
            "records_written": records_written,
            "error_message": str(exc),
        }
