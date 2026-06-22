from typing import Optional


class BusinessError(Exception):
    code: int = 1000
    status_code: int = 400

    def __init__(self, message: str = "业务错误", code: Optional[int] = None):
        self.message = message
        if code:
            self.code = code


class NotFoundError(BusinessError):
    code = 1001
    status_code = 404

    def __init__(self, message: str = "资源不存在"):
        super().__init__(message, self.code)


class PermissionError(BusinessError):
    code = 1002
    status_code = 403

    def __init__(self, message: str = "权限不足"):
        super().__init__(message, self.code)


class ValidationError(BusinessError):
    code = 1003
    status_code = 400

    def __init__(self, message: str = "数据校验失败"):
        super().__init__(message, self.code)


class ConflictError(BusinessError):
    code = 1004
    status_code = 409

    def __init__(self, message: str = "操作冲突"):
        super().__init__(message, self.code)


class AuthError(BusinessError):
    code = 2001
    status_code = 401

    def __init__(self, message: str = "认证失败"):
        super().__init__(message, self.code)


class TokenExpiredError(AuthError):
    code = 2002
    status_code = 401

    def __init__(self, message: str = "Token已过期"):
        super().__init__(message)


class TokenInvalidError(AuthError):
    code = 2003
    status_code = 401

    def __init__(self, message: str = "Token无效"):
        super().__init__(message)


def register_exception_handlers(app):
    from fastapi import Request, status
    from fastapi.responses import JSONResponse
    from fastapi.exceptions import RequestValidationError
    from starlette.exceptions import HTTPException
    from app.core.logger import logger

    @app.exception_handler(BusinessError)
    async def business_exception_handler(request: Request, exc: BusinessError):
        logger.warning(f"Business error: {exc.message}")
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "code": exc.code,
                "message": exc.message,
                "request_id": getattr(request.state, "request_id", None),
            }
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        errors = []
        for error in exc.errors():
            field = ".".join(str(loc) for loc in error["loc"])
            errors.append(f"{field}: {error['msg']}")
        message = "; ".join(errors)
        logger.warning(f"Validation error: {message}")
        return JSONResponse(
            status_code=400,
            content={
                "code": 1003,
                "message": message,
                "request_id": getattr(request.state, "request_id", None),
            }
        )

    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "code": exc.status_code,
                "message": exc.detail,
                "request_id": getattr(request.state, "request_id", None),
            }
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        logger.exception(f"Unhandled exception: {exc}")
        return JSONResponse(
            status_code=500,
            content={
                "code": 9999,
                "message": "服务内部错误",
                "request_id": getattr(request.state, "request_id", None),
            }
        )