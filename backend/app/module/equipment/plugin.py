from fastapi import FastAPI
from app.plugin.base import PluginBase


class Plugin(PluginBase):
    name = "equipment"
    description = "设备管理模块"
    depends_on = ["auth"]

    def setup(self, app: FastAPI):
        from app.module.equipment.api.equipment import router as equipment_router
        app.include_router(equipment_router, prefix="/api/v1")