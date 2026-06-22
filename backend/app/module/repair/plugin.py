from fastapi import FastAPI
from app.plugin.base import PluginBase


class Plugin(PluginBase):
    name = "repair"
    description = "维修管理模块"
    depends_on = ["auth"]

    def setup(self, app: FastAPI):
        from app.module.repair.api.repair import router as repair_router
        app.include_router(repair_router, prefix="/api/v1")