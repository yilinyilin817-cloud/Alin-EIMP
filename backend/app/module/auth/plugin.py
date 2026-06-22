from fastapi import FastAPI
from app.plugin.base import PluginBase


class Plugin(PluginBase):
    name = "auth"
    description = "认证模块"
    depends_on = []

    def setup(self, app: FastAPI):
        from app.module.auth.api.auth import router as auth_router
        app.include_router(auth_router, prefix="/api/v1")