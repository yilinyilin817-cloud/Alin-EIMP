import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.core.config import settings
from app.core.exceptions import register_exception_handlers
from app.core.middleware import register_middlewares
from app.plugin.loader import plugin_loader
from app.core.logger import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(f"Starting EIMP API v{settings.VERSION}")
    os.makedirs("uploads", exist_ok=True)
    yield
    logger.info("Shutting down EIMP API")


def create_app() -> FastAPI:
    app = FastAPI(
        title="EIMP 设备点检管理平台 API",
        version=settings.VERSION,
        description="Enterprise Inspection Management Platform",
        docs_url="/api/docs" if settings.DEBUG else None,
        redoc_url="/api/redoc" if settings.DEBUG else None,
        openapi_url="/api/openapi.json",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

    register_exception_handlers(app)
    register_middlewares(app)
    plugin_loader.load_all(app)

    return app


app = create_app()


@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": settings.VERSION}