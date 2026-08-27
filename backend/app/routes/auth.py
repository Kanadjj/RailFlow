from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/login")
def login(data: LoginRequest):
    return {
        "token": "dummy_jwt_token",
        "user": {
            "id": 1,
            "name": "Admin User",
            "role": "ADMIN"
        }
    }