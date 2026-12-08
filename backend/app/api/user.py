from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.common.response import Response
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.user import UserResponse, UserUpdateRequest
from app.services import user_service
from app.database import get_db

router = APIRouter(prefix="/user", tags=["User info"])


@router.get("/info")
def get_user_info(current_user: User = Depends(get_current_user)):
    """Obtain the info of the currently logged-in user"""
    return Response.success(data=user_service.get_user_info(current_user))


@router.put("/update")
def update_user_info(
    data: UserUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Update current user info"""
    res = user_service.update_user_info(db, current_user, data)
    return Response.success(data=res)
