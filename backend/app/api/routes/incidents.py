from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.incident import IncidentListResponse
from app.services.incident_service import list_incidents as list_incidents_service

router = APIRouter()


@router.get("", response_model=IncidentListResponse)
def list_incidents(
    mode: str | None = Query(default=None, description="Transport mode, for example rail, tube, road."),
    route_name: str | None = Query(default=None, description="Route or line name."),
    severity: str | None = Query(default=None, description="Incident severity."),
    limit: int = Query(default=50, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
) -> IncidentListResponse:
    total, incidents = list_incidents_service(
        db,
        mode=mode,
        route_name=route_name,
        severity=severity,
        limit=limit,
        offset=offset,
    )
    return IncidentListResponse(
        total=total,
        limit=limit,
        offset=offset,
        data=incidents,
    )
