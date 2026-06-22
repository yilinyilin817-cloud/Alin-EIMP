from fastapi import FastAPI
from app.plugin.base import PluginBase


class Plugin(PluginBase):
    name = "statistics"
    description = "统计分析模块"
    depends_on = []

    def setup(self, app: FastAPI):
        from app.module.statistics.api.statistics import router as stats_router
        app.include_router(stats_router, prefix="/api/v1")
