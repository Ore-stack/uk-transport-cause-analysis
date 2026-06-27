from fastapi import APIRouter

router = APIRouter()


@router.get("/latest")
def latest_weather() -> dict[str, str | float]:
    return {
        "location": "Greater London",
        "condition": "clear",
        "temperature_c": 12.4,
        "wind_speed_mph": 8.1,
    }
