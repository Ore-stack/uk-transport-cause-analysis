from datetime import UTC, datetime

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.api.deps import get_db
from app.db.models import Base, Incident, Source
from app.main import app


engine = create_engine(
    "sqlite+pysqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base.metadata.create_all(engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def seed_incidents() -> None:
    with TestingSessionLocal() as db:
        if db.query(Incident).count() > 0:
            return

        source = Source(name="national-rail", source_type="rail", base_url="https://example.test")
        db.add(source)
        db.flush()
        db.add_all(
            [
                Incident(
                    source_id=source.id,
                    external_id="test-rail-1",
                    mode="rail",
                    route_name="West Coast Main Line",
                    location="London Euston",
                    severity="high",
                    description="Signal failure causing major delays.",
                    observed_at=datetime(2026, 1, 15, 8, 30, tzinfo=UTC),
                ),
                Incident(
                    source_id=source.id,
                    external_id="test-rail-2",
                    mode="tube",
                    route_name="Victoria line",
                    location="Victoria line",
                    severity="medium",
                    description="Reduced service due to train availability.",
                    observed_at=datetime(2026, 1, 15, 9, 5, tzinfo=UTC),
                ),
            ]
        )
        db.commit()


def test_list_incidents() -> None:
    seed_incidents()
    response = client.get("/incidents")

    assert response.status_code == 200
    body = response.json()
    assert body["total"] >= 1
    assert body["limit"] == 50
    assert body["offset"] == 0
    assert len(body["data"]) >= 1


def test_filter_incidents_by_mode() -> None:
    seed_incidents()
    response = client.get("/incidents", params={"mode": "rail"})

    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 1
    assert body["data"][0]["mode"] == "rail"


def test_filter_incidents_by_route_name_and_severity() -> None:
    seed_incidents()
    response = client.get(
        "/incidents",
        params={"route_name": "Victoria line", "severity": "medium", "limit": 10, "offset": 0},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 1
    assert body["data"][0]["route_name"] == "Victoria line"
