from datetime import datetime

from pydantic import BaseModel, ConfigDict


class IncidentOut(BaseModel):
    id: int
    source_id: int | None
    source_name: str | None
    external_id: str | None
    mode: str
    route_name: str | None
    location: str
    severity: str
    description: str
    observed_at: datetime
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class IncidentListResponse(BaseModel):
    total: int
    limit: int
    offset: int
    data: list[IncidentOut]
