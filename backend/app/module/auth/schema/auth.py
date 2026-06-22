from datetime import datetime
from pydantic import BaseModel, EmailStr, field_validator


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str
    expires_in: int


class LoginRequest(BaseModel):
    username: str
    password: str


class RefreshTokenRequest(BaseModel):
    refresh_token: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: str | None
    phone: str | None
    full_name: str | None
    department_id: int | None
    role: str
    status: str
    last_login_at: datetime | None
    created_at: datetime

    class Config:
        from_attributes = True