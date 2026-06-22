from fastapi import APIRouter, Depends, Query

from app.core.security import decode_token
from app.core.response import ApiResponse, PageResponse
from app.core.exceptions import AuthError
from app.module.auth.crud.user_crud import UserCRUD
from app.module.notification.crud.notification_crud import NotificationCRUD
from app.module.notification.schema.notification import (
    NotificationResponse, UnreadCountResponse, NotificationUpdate,
)

router = APIRouter(prefix="/notifications", tags=["通知"])

oauth2_scheme = None


async def get_current_user_from_token(token: str):
    payload = decode_token(token)
    if not payload:
        raise AuthError()
    user = await UserCRUD.get_by_username(payload.get("sub"))
    if not user:
        raise AuthError()
    return user


@router.get("", response_model=ApiResponse[PageResponse[NotificationResponse]])
async def list_notifications(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status: str = Query("all"),
    authorization: str = Query("", alias="authorization"),
):
    user = await get_current_user_from_token(authorization.replace("Bearer ", ""))
    items, total = await NotificationCRUD.list_by_user(user.id, status, page, page_size)
    return ApiResponse(data=PageResponse.from_query(items, total, page, page_size))


@router.get("/unread-count", response_model=ApiResponse[UnreadCountResponse])
async def get_unread_count(authorization: str = Query("", alias="authorization")):
    user = await get_current_user_from_token(authorization.replace("Bearer ", ""))
    count = await NotificationCRUD.get_unread_count(user.id)
    return ApiResponse(data=UnreadCountResponse(count=count))


@router.put("/{notification_id}/read", response_model=ApiResponse)
async def mark_notification_read(notification_id: int, authorization: str = Query("", alias="authorization")):
    user = await get_current_user_from_token(authorization.replace("Bearer ", ""))
    success = await NotificationCRUD.mark_read(notification_id, user.id)
    if not success:
        return ApiResponse(message="通知不存在", code=404)
    return ApiResponse(message="标记已读成功")


@router.put("/read-all", response_model=ApiResponse)
async def mark_all_read(authorization: str = Query("", alias="authorization")):
    user = await get_current_user_from_token(authorization.replace("Bearer ", ""))
    count = await NotificationCRUD.mark_all_read(user.id)
    return ApiResponse(message=f"已标记 {count} 条为已读")


@router.delete("/{notification_id}", response_model=ApiResponse)
async def delete_notification(notification_id: int, authorization: str = Query("", alias="authorization")):
    user = await get_current_user_from_token(authorization.replace("Bearer ", ""))
    success = await NotificationCRUD.delete(notification_id, user.id)
    if not success:
        return ApiResponse(message="通知不存在", code=404)
    return ApiResponse(message="删除成功")
