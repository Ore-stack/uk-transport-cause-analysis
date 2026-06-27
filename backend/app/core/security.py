from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader

from app.core.config import settings

api_key_header = APIKeyHeader(name="X-Admin-API-Key", auto_error=False)


def require_admin_api_key(api_key: str | None = Security(api_key_header)) -> None:
    if settings.admin_api_key is None:
        return

    if api_key != settings.admin_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid admin API key",
        )
