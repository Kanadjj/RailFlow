from fastapi import APIRouter

router = APIRouter(
    prefix="/map",
    tags=["Interactive Map"]
)


@router.get("")
def get_map():
    return {
        "stations": [
            {
                "id": 1,
                "name": "Station A",
                "latitude": 19.0760,
                "longitude": 72.8777
            },
            {
                "id": 2,
                "name": "Station B",
                "latitude": 19.1000,
                "longitude": 72.9000
            }
        ],
        "corridors": [
            {
                "id": 1,
                "name": "Demo Corridor",
                "start_station_id": 1,
                "end_station_id": 2
            }
        ],
        "assets": [
            {
                "id": 1,
                "name": "Signal 101",
                "asset_type": "SIGNAL",
                "latitude": 19.0800,
                "longitude": 72.8800,
                "status": "ACTIVE"
            }
        ],
        "maintenance_locations": [
            {
                "maintenance_request_id": 1,
                "latitude": 19.0820,
                "longitude": 72.8830,
                "status": "PENDING"
            }
        ],
        "active_blocks": [
            {
                "block_id": 1,
                "corridor_id": 1,
                "status": "ACTIVE"
            }
        ],
        "emergency_locations": []
    }