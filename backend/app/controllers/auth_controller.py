from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.user import LoginRequest, TokenPair
from app.api.deps import get_db
from app.services.user_service import UserService

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=TokenPair)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    svc = UserService(db)
    try:
        access, refresh = svc.authenticate(email=payload.email, password=payload.password)
        return {"access_token": access, "refresh_token": refresh, "token_type": "bearer"}
    except PermissionError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))