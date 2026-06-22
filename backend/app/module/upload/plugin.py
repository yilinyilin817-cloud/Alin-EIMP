from fastapi import FastAPI
from app.plugin.base import PluginBase


class Plugin(PluginBase):
    name = "upload"
    description = "文件上传模块"
    depends_on = []

    def setup(self, app: FastAPI):
        from app.module.upload.api.upload import router as upload_router
        app.include_router(upload_router, prefix="/api/v1")
