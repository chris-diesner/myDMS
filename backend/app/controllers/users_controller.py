from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, UserPublic, UserUpdate
from app.api.deps import get_db, get_current_user
from app.services.user_service import UserService
from app.models.user import User

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=UserPublic, status_code=201)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    svc = UserService(db)
    try:
        user = svc.register(email=payload.email, full_name=payload.full_name, password=payload.password)
        return user
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/me", response_model=UserPublic)
def read_me(current_user: User = Depends(get_current_user)):
    return current_user


@router.patch("/me", response_model=UserPublic)
def update_me(update: UserUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    svc = UserService(db)
    return svc.update_me(current_user.id, full_name=update.full_name, password=update.password)