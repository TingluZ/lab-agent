from fastapi import APIRouter, Depends
from app.schemas.auth import LoginRequest
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.schemas.user import UserResponse
from app.utils.password import verify_password
from app.utils.jwt import create_access_token

router = APIRouter(prefix="/auth", tags=["Verify permissions"])


@router.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):
    # query database based on user
    user = db.query(User).filter(User.username == data.username).first()

    # check if username and password are correct
    if not user or not verify_password(data.password, user.password):
        return {"code": 400, "message": "User name or Password is incorrect."}
    # verify the status of the account
    if user.status != 1:
        return {"code": 403, "message": "Account has been deactivated!"}
    # create token
    token = create_access_token(user_id=user.id)
    # return message
    return {
        "code": 200,
        "message": "Success",
        "data": {"token": token, "user": UserResponse.model_validate(user)},
    }


# test http://127.0.0.1:8000/docs
