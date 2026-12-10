from app.common.exceptions import BusinessException
from app.models.user import User
from app.schemas.user import UserResponse, UserUpdateRequest
from sqlalchemy.orm import Session

from app.utils.password import hash_password, verify_password


def get_user_info(user: User) -> UserResponse:
    return UserResponse.model_validate(user)


def update_user_info(db: Session, user: User, data: UserUpdateRequest):

    user_dict = data.model_dump(exclude_none=True)  # pydantic object to dict
    for field, value in user_dict.items():
        setattr(user, field, value)

    db.commit()
    db.refresh(user)

    return UserResponse.model_validate(user)


def update_password(db: Session, user: User, data: UserUpdateRequest):
    if not verify_password(password=data.old_password, hashed_password=user.password):
        raise BusinessException(message="Old password is wrong")
    if data.old_password == data.new_password:
        raise BusinessException(
            message="New password and old password need to be different"
        )
    user.password = hash_password(data.new_password)
    db.commit()
