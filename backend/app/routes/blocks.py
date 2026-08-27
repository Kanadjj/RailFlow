from fastapi import APIRouter

router = APIRouter(
    prefix="/blocks",
    tags=["Blocks"]
)


@router.get("")
def get_blocks():
    return [
        {
            "id": 1,
            "corridor_id": 1,
            "start_time": "10:00",
            "end_time": "12:00",
            "maintenance_request_ids": [1, 2],
            "optimization_score": 92,
            "reason": "Low traffic maintenance window"
        }
    ]