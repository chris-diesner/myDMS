from pydantic import BaseModel, EmailStr

# ---- Basis-Schema  ----
class UserBase(BaseModel):
    email: EmailStr
    full_name: str | None = None
    is_active: bool | None = True
    is_superuser: bool | None = False

# ---- Eingaben (Requests) ----
class UserCreate(BaseModel):
    email: EmailStr
    full_name: str | None = None
    password: str

class UserUpdate(BaseModel):
    full_name: str | None = None
    password: str | None = None
    is_active: bool | None = None

# ---- Ausgaben (Responses) ----
class UserPublic(UserBase):
    id: int

    class Config:
        from_attributes = True 

# ---- Auth / Token ----
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
