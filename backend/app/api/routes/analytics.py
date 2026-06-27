from fastapi import APIRouter

router = APIRouter()


@router.get("/summary")
def analytics_summary() -> dict[str, int | float | dict[str, int]]:
    return {
        "total_incidents": 2,
        "high_severity_incidents": 1,
        "average_delay_minutes": 18.5,
        "top_factors": {
            "signalling": 1,
            "train_availability": 1,
        },
    }
