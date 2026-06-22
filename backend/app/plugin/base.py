from fastapi import FastAPI
from typing import List, Dict, Optional


class PluginBase:
    name: str = ""
    description: str = ""
    depends_on: List[str] = []

    def setup(self, app: FastAPI):
        pass

    def teardown(self):
        pass


class PluginRegistry:
    def __init__(self):
        self.plugins: Dict[str, PluginBase] = {}
        self.order: List[str] = []

    def register(self, plugin: PluginBase):
        self.plugins[plugin.name] = plugin

    def set_order(self, order: List[str]):
        self.order = order

    def get_all(self):
        return [self.plugins[name] for name in self.order if name in self.plugins]


plugin_registry = PluginRegistry()