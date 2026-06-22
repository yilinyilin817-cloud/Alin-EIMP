from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import verify_password, create_access_token, create_refresh_token
from app.core.config import settings
from app.core.response import ApiResponse
from app.core.exceptions import AuthError, TokenExpiredError, TokenInvalidError
from app.module.auth.crud.user_crud import UserCRUD
from app.module.auth.schema.auth import Token, LoginRequest, RefreshTokenRequest, UserResponse

router = APIRouter(prefix="/auth", tags=["认证"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


@router.post("/login", response_model=ApiResponse[Token])
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = await UserCRUD.get_by_username(form_data.username)
    if not user or not verify_password(form_data.password, user.password_hash):
        raise AuthError("用户名或密码错误")

    access_token = create_access_token(
        data={"sub": user.username, "user_id": user.id},
        expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    refresh_token = create_refresh_token(data={"sub": user.username, "user_id": user.id})

    return ApiResponse(
        data=Token(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        )
    )


@router.post("/refresh", response_model=ApiResponse[Token])
async def refresh_token(request: RefreshTokenRequest):
    from app.core.security import decode_token

    payload = decode_token(request.refresh_token)
    if not payload:
        raise TokenInvalidError()

    user = await UserCRUD.get_by_username(payload.get("sub"))
    if not user:
        raise TokenInvalidError()

    access_token = create_access_token(
        data={"sub": user.username, "user_id": user.id},
        expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
    )

    return ApiResponse(
        data=Token(
            access_token=access_token,
            refresh_token=request.refresh_token,
            token_type="bearer",
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        )
    )


@router.get("/me", response_model=ApiResponse[UserResponse])
async def get_current_user(token: str = Depends(oauth2_scheme)):
    from app.core.security import decode_token

    payload = decode_token(token)
    if not payload:
        raise TokenInvalidError()

    user = await UserCRUD.get_by_username(payload.get("sub"))
    if not user:
        raise AuthError()

    return ApiResponse(data=UserResponse.from_orm(user))