from sqlalchemy import select

from app.db.models import Source
from app.db.session import SessionLocal

SOURCES = [
    {
        "name": "national-rail",
        "source_type": "rail",
        "base_url": "https://www.nationalrail.co.uk/",
    },
    {
        "name": "tfl",
        "source_type": "urban-transport",
        "base_url": "https://api.tfl.gov.uk/",
    },
    {
        "name": "met-office",
        "source_type": "weather",
        "base_url": "https://www.metoffice.gov.uk/",
    },
    {
        "name": "national-highways",
        "source_type": "road",
        "base_url": "https://nationalhighways.co.uk/",
    },
]


def seed_sources() -> int:
    inserted = 0

    with SessionLocal() as db:
        for payload in SOURCES:
            existing = db.scalar(select(Source).where(Source.name == payload["name"]))
            if existing is not None:
                existing.source_type = payload["source_type"]
                existing.base_url = payload["base_url"]
                continue

            db.add(Source(**payload))
            inserted += 1

        db.commit()

    return inserted


if __name__ == "__main__":
    count = seed_sources()
    print(f"Seeded {count} new sources.")
