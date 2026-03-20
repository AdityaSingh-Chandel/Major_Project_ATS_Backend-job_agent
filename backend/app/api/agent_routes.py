from fastapi import APIRouter, HTTPException
from app.services.agent_service import register_user

router = APIRouter()


@router.post("/register")
def register(data: dict):
    try:
        user = register_user(data)
        return {
            "message": "User registered successfully",
            "user": user
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))