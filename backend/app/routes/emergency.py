from fastapi import APIRouter
from pydantic import BaseModel


router = APIRouter(
    prefix="/emergency",
    tags=["Emergency"]
)


class EmergencyRequest(BaseModel):
    maintenance_request_id: int


@router.post("")
def handle_emergency(data: EmergencyRequest):
    return {
        "message": "Emergency received",
        "maintenance_request_id": data.maintenance_request_id,
        "action": "Re-optimization triggered",
        "status": "PROCESSING"
    }