from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Source


def get_source_by_name(db: Session, name: str) -> Source | None:
    return db.scalar(select(Source).where(Source.name == name))


def get_or_create_source(
    db: Session,
    *,
    name: str,
    source_type: str,
    base_url: str | None = None,
) -> Source:
    source = get_source_by_name(db, name)
    if source is not None:
        return source

    source = Source(name=name, source_type=source_type, base_url=base_url)
    db.add(source)
    db.flush()
    return source
