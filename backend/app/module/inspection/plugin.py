from fastapi import FastAPI
from app.plugin.base import PluginBase


class Plugin(PluginBase):
    name = "inspection"
    description = "点检管理模块"
    depends_on = ["auth"]

    def setup(self, app: FastAPI):
        from app.module.inspection.api.inspection import router as inspection_router
        app.include_router(inspection_router, prefix="/api/v1")