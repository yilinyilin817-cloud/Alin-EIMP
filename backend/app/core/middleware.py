import uuid
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

from app.core.logger import logger


async def request_id_middleware(request: Request, call_next):
    request.state.request_id = str(uuid.uuid4())[:8]
    response = await call_next(request)
    response.headers["X-Request-ID"] = request.state.request_id
    return response


async def logging_middleware(request: Request, call_next):
    logger.info(f"Request: {request.method} {request.url}")
    response = await call_next(request)
    logger.info(f"Response: {response.status_code}")
    return response


def register_middlewares(app):
    app.add_middleware(BaseHTTPMiddleware, dispatch=request_id_middleware)
    app.add_middleware(BaseHTTPMiddleware, dispatch=logging_middleware)