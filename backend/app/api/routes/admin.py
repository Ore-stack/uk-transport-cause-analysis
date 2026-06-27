from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.core.security import require_admin_api_key
from app.ingestion.tfl_workflow import run_tfl_ingestion

router = APIRouter(dependencies=[Depends(require_admin_api_key)])


@router.get("/summary")
def admin_summary() -> dict[str, int | str]:
    return {
        "status": "ready",
        "queued_ingestion_jobs": 0,
        "failed_ingestion_jobs": 0,
    }


@router.post("/ingest/tfl")
def trigger_tfl_ingestion(db: Session = Depends(get_db)) -> dict[str, int | str | None]:
    return run_tfl_ingestion(db)
