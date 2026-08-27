from fastapi import APIRouter

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("")
def get_dashboard():
    return {
        "pending_requests": 8,
        "active_blocks": 3,
        "emergency_jobs": 1,
        "total_assets": 6
    }