from fastapi import FastAPI

from app.api.routes import admin, analytics, health, incidents, roadworks, weather
from app.core.config import settings
from app.core.logging import configure_logging


def create_app() -> FastAPI:
    configure_logging()

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        docs_url="/docs",
        redoc_url="/redoc",
    )

    app.include_router(health.router, tags=["health"])
    app.include_router(admin.router, prefix="/admin", tags=["admin"])
    app.include_router(incidents.router, prefix="/incidents", tags=["incidents"])
    app.include_router(weather.router, prefix="/weather", tags=["weather"])
    app.include_router(roadworks.router, prefix="/roadworks", tags=["roadworks"])
    app.include_router(analytics.router, prefix="/analytics", tags=["analytics"])

    return app


app = create_app()
