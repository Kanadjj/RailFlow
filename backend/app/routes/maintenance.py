from fastapi import APIRouter

router = APIRouter(
    prefix="/maintenance",
    tags=["Maintenance"]
)


@router.get("")
def get_maintenance():
    return [
        {
            "id": 1,
            "asset_id": 2,
            "corridor_id": 1,
            "duration_minutes": 120,
            "severity": "HIGH",
            "criticality": "HIGH",
            "urgency": "HIGH",
            "status": "PENDING",
            "is_emergency": False
        },
        {
            "id": 2,
            "asset_id": 4,
            "corridor_id": 2,
            "duration_minutes": 60,
            "severity": "MEDIUM",
            "criticality": "MEDIUM",
            "urgency": "MEDIUM",
            "status": "PENDING",
            "is_emergency": False
        }
    ]
