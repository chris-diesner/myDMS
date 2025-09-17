from typing import Optional
from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository
from app.core.security import verify_password, hash_password, create_token
from app.core.config import settings
from app.models.user import User


class UserService:
    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    # Registrierung
    def register(self, *, email: str, full_name: Optional[str], password: str) -> User:
        if self.repo.get_by_email(email):
            raise ValueError("Email already registered")
        return self.repo.create(email=email, full_name=full_name, hashed_password=hash_password(password))

    # Login / Token
    def authenticate(self, *, email: str, password: str) -> tuple[str, str]:
        user = self.repo.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            raise PermissionError("Invalid credentials")
        access = create_token({"sub": str(user.id)}, settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        refresh = create_token({"sub": str(user.id), "type": "refresh"}, settings.REFRESH_TOKEN_EXPIRE_MINUTES)
        return access, refresh

    # Profil lesen/ändern
    def get_me(self, user_id: int) -> User:
        user = self.repo.get_by_id(user_id)
        if not user or not user.is_active:
            raise PermissionError("User not found or inactive")
        return user

    def update_me(self, user_id: int, *, full_name: Optional[str] = None, password: Optional[str] = None) -> User:
        user = self.get_me(user_id)
        hashed = hash_password(password) if password else None
        return self.repo.update(user, full_name=full_name, hashed_password=hashed)