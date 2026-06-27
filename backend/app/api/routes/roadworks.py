from fastapi import APIRouter

router = APIRouter()


@router.get("")
def list_roadworks() -> list[dict[str, str]]:
    return [
        {
            "id": "rw-001",
            "authority": "Transport for London",
            "road": "A501",
            "status": "planned",
            "impact": "lane closure",
        }
    ]
