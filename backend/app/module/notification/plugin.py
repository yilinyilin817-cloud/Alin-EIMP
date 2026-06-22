from fastapi import FastAPI
from app.plugin.base import PluginBase


class Plugin(PluginBase):
    name = "notification"
    description = "通知模块"
    depends_on = []

    def setup(self, app: FastAPI):
        from app.module.notification.api.notification import router as notif_router
        from app.module.notification.api.websocket import router as ws_router
        app.include_router(notif_router, prefix="/api/v1")
        app.include_router(ws_router)
