from fastapi import APIRouter, HTTPException
from app.models.user import UserCreate, UserResponse
from app.services import user_service

router = APIRouter(prefix="/users", tags=["users"])


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Get a user by ID",
)
def get_by_user_id(user_id: str) -> UserResponse:
    try:
        return user_service.get_by_user_id(user_id)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post(
    "/",
    response_model=UserResponse,
    status_code=201,
    summary="Create a new user",
)
def create_user(user: UserCreate) -> UserResponse:
    try:
        return user_service.create_user(user)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
