from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.user import User
from app.schema.user import RegisterRequest, UserResponse
from encode import hash_password

router = APIRouter(
    prefix="/api",
    tags=["Authentication"]
)


@router.post("/register", response_model=UserResponse)
def register(
    data: RegisterRequest,
    db: Session = Depends(get_db)
):
    old_user = db.query(User).filter(
        (User.username == data.username) |
        (User.email == data.email)
    ).first()

    if old_user:
        raise HTTPException(
            status_code=400,
            detail="Username or email already exists"
        )

    user = User(
        username=data.username,
        email=data.email,
        hashed_password=hash_password(data.password),
        role="user"
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user
