from datetime import UTC, datetime
from typing import Any

import httpx

from app.core.config import settings
from app.services.ingestion_service import NormalizedIncident

TFL_SOURCE_NAME = "tfl"
TFL_MODES = ("tube", "dlr", "overground", "elizabeth-line")
GOOD_SERVICE_SEVERITY = 10


def fetch_line_status(
    *,
    modes: tuple[str, ...] = TFL_MODES,
    timeout_seconds: float = 15.0,
) -> list[dict[str, Any]]:
    url = f"{settings.tfl_base_url.rstrip('/')}/Line/Mode/{','.join(modes)}/Status"
    params = {}
    if settings.tfl_app_key:
        params["app_key"] = settings.tfl_app_key

    with httpx.Client(timeout=timeout_seconds) as client:
        response = client.get(url, params=params)
        response.raise_for_status()
        return response.json()


def normalize_line_status(payload: list[dict[str, Any]]) -> list[NormalizedIncident]:
    observed_at = datetime.now(UTC)
    incidents: list[NormalizedIncident] = []

    for line in payload:
        line_id = str(line.get("id") or "").strip()
        line_name = str(line.get("name") or line_id).strip()
        mode = str(line.get("modeName") or "unknown").strip()

        for status in line.get("lineStatuses", []):
            severity_code = _to_int(status.get("statusSeverity"))
            if severity_code == GOOD_SERVICE_SEVERITY:
                continue

            severity_label = str(status.get("statusSeverityDescription") or "Disruption").strip()
            reason = str(status.get("reason") or severity_label).strip()
            disruption_id = status.get("id") or status.get("lineStatusId") or severity_code

            incidents.append(
                {
                    "external_id": f"tfl:{line_id}:{disruption_id}",
                    "mode": mode,
                    "route_name": line_name,
                    "location": line_name,
                    "severity": _map_tfl_severity(severity_code),
                    "description": reason,
                    "observed_at": observed_at,
                }
            )

    return incidents


def _to_int(value: Any) -> int | None:
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _map_tfl_severity(status_severity: int | None) -> str:
    if status_severity is None:
        return "unknown"
    if status_severity <= 5:
        return "high"
    if status_severity <= 9:
        return "medium"
    return "low"
