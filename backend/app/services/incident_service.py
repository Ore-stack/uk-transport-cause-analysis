from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db.models import Incident
from app.schemas.incident import IncidentOut


def list_incidents(
    db: Session,
    *,
    mode: str | None = None,
    route_name: str | None = None,
    severity: str | None = None,
    limit: int = 50,
    offset: int = 0,
) -> tuple[int, list[IncidentOut]]:
    filters = []
    if mode:
        filters.append(Incident.mode == mode)
    if route_name:
        filters.append(Incident.route_name == route_name)
    if severity:
        filters.append(Incident.severity == severity)

    total_query = select(func.count()).select_from(Incident)
    data_query = select(Incident).order_by(Incident.observed_at.desc(), Incident.id.desc())

    if filters:
        total_query = total_query.where(*filters)
        data_query = data_query.where(*filters)

    total = db.scalar(total_query) or 0
    incidents = db.scalars(data_query.limit(limit).offset(offset)).all()

    return total, [_to_schema(incident) for incident in incidents]


def _to_schema(incident: Incident) -> IncidentOut:
    return IncidentOut(
        id=incident.id,
        source_id=incident.source_id,
        source_name=incident.source.name if incident.source else None,
        external_id=incident.external_id,
        mode=incident.mode,
        route_name=incident.route_name,
        location=incident.location,
        severity=incident.severity,
        description=incident.description,
        observed_at=incident.observed_at,
        created_at=incident.created_at,
    )
