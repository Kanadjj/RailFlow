from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(
    prefix="/optimize",
    tags=["Optimization"]
)


class OptimizeRequest(BaseModel):
    maintenance_request_ids: list[int]


@router.post("")
def optimize(data: OptimizeRequest):
    return {
        "message": "Optimization request received",
        "maintenance_request_ids": data.maintenance_request_ids,
        "optimized_blocks": [
            {
                "block_id": 1,
                "corridor_id": 1,
                "maintenance_request_ids": data.maintenance_request_ids,
                "start_time": "10:00",
                "end_time": "12:00",
                "optimization_score": 90,
                "reason": "Dummy optimized maintenance plan"
            }
        ]
    }