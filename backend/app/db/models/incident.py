from datetime import UTC, datetime

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.models import Base


class Incident(Base):
    __tablename__ = "transport_incidents"

    id: Mapped[int] = mapped_column(primary_key=True)
    source_id: Mapped[int | None] = mapped_column(ForeignKey("sources.id", ondelete="SET NULL"))
    external_id: Mapped[str | None] = mapped_column(String(120), unique=True, index=True)
    mode: Mapped[str] = mapped_column(String(50), index=True)
    route_name: Mapped[str | None] = mapped_column(String(120), index=True)
    location: Mapped[str] = mapped_column(String(250), index=True)
    severity: Mapped[str] = mapped_column(String(50), index=True)
    description: Mapped[str] = mapped_column(Text)
    observed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC),
    )

    source = relationship("Source", back_populates="incidents")
    factors = relationship("Factor", back_populates="incident")
