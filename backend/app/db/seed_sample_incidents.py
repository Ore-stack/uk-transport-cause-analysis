from datetime import UTC, datetime, timedelta

from sqlalchemy import select

from app.db.models import Factor, Incident, Source
from app.db.seed_sources import seed_sources
from app.db.session import SessionLocal

SAMPLE_INCIDENTS = [
    {
        "source_name": "national-rail",
        "external_id": "sample-nr-001",
        "mode": "rail",
        "route_name": "West Coast Main Line",
        "location": "London Euston",
        "severity": "high",
        "description": "Signal failure causing major delays between London Euston and Watford Junction.",
        "observed_at": datetime(2026, 1, 15, 8, 30, tzinfo=UTC),
        "factors": [
            {"factor_type": "infrastructure", "label": "signalling", "confidence": 0.92},
            {"factor_type": "network", "label": "peak-hour-congestion", "confidence": 0.63},
        ],
    },
    {
        "source_name": "tfl",
        "external_id": "sample-tfl-001",
        "mode": "tube",
        "route_name": "Victoria line",
        "location": "Victoria line",
        "severity": "medium",
        "description": "Reduced service due to train availability.",
        "observed_at": datetime(2026, 1, 15, 9, 5, tzinfo=UTC),
        "factors": [
            {"factor_type": "fleet", "label": "train-availability", "confidence": 0.87},
        ],
    },
    {
        "source_name": "national-highways",
        "external_id": "sample-nh-001",
        "mode": "road",
        "route_name": "M25",
        "location": "M25 Junction 10",
        "severity": "medium",
        "description": "Lane closure and slow traffic after an earlier collision.",
        "observed_at": datetime.now(UTC) - timedelta(hours=2),
        "factors": [
            {"factor_type": "incident", "label": "collision", "confidence": 0.81},
            {"factor_type": "roadworks", "label": "lane-closure", "confidence": 0.58},
        ],
    },
]


def seed_sample_incidents() -> int:
    seed_sources()
    inserted = 0

    with SessionLocal() as db:
        sources = {
            source.name: source
            for source in db.scalars(select(Source).where(Source.name.in_({item["source_name"] for item in SAMPLE_INCIDENTS})))
        }

        for payload in SAMPLE_INCIDENTS:
            existing = db.scalar(
                select(Incident).where(Incident.external_id == payload["external_id"])
            )
            if existing is not None:
                continue

            incident = Incident(
                source_id=sources[payload["source_name"]].id,
                external_id=payload["external_id"],
                mode=payload["mode"],
                route_name=payload["route_name"],
                location=payload["location"],
                severity=payload["severity"],
                description=payload["description"],
                observed_at=payload["observed_at"],
            )
            db.add(incident)
            db.flush()

            for factor_payload in payload["factors"]:
                db.add(Factor(incident_id=incident.id, **factor_payload))

            inserted += 1

        db.commit()

    return inserted


if __name__ == "__main__":
    count = seed_sample_incidents()
    print(f"Seeded {count} new sample incidents.")
