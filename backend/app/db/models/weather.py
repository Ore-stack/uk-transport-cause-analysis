from datetime import UTC, datetime
from typing import Optional

from sqlalchemy import DateTime, String, Float, JSON, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class WeatherObservation(Base):
    __tablename__ = "weather_observations"

    id: Mapped[int] = mapped_column(primary_key=True)
    observed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    station_id: Mapped[Optional[str]] = mapped_column(String(64), index=True, nullable=True)
    location: Mapped[Optional[str]] = mapped_column(String(250), index=True, nullable=True)

    temperature_c: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    precipitation_mm: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    wind_speed_m_s: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    wind_direction_deg: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    humidity_pct: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    visibility_m: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    pressure_hpa: Mapped[Optional[float]] = mapped_column(Float, nullable=True)

    raw: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)

    source_id: Mapped[Optional[int]] = mapped_column(ForeignKey("sources.id"), nullable=True)
    source = relationship("Source", back_populates="weather_observations", lazy="joined")

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC)
    )

    def __repr__(self) -> str:  # pragma: no cover - helper
        return (
            f"<WeatherObservation id={self.id} station={self.station_id} "
            f"observed_at={self.observed_at} temp={self.temperature_c}>"
        )