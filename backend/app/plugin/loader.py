import importlib
from pathlib import Path
from typing import Dict
from fastapi import FastAPI
from app.plugin.base import PluginBase, plugin_registry
from app.core.logger import logger


class PluginLoader:
    def __init__(self):
        self.loaded: Dict[str, PluginBase] = {}

    def load_all(self, app: FastAPI):
        self._load_modules(app)
        self._resolve_dependencies()

    def _load_modules(self, app: FastAPI):
        modules_dir = Path(__file__).parent.parent / "module"
        for module_path in modules_dir.iterdir():
            if not module_path.is_dir():
                continue
            plugin_file = module_path / "plugin.py"
            if plugin_file.exists():
                module_name = f"app.module.{module_path.name}"
                self._load_plugin(module_name, app)

    def _load_plugin(self, module_name: str, app: FastAPI):
        try:
            mod = importlib.import_module(module_name)
            if hasattr(mod, "Plugin"):
                plugin = mod.Plugin()
                plugin.setup(app)
                name = module_name.split(".")[-1]
                self.loaded[name] = plugin
                plugin_registry.register(plugin)
                logger.info(f"Plugin loaded: {name}")
        except Exception as e:
            logger.error(f"Failed to load module {module_name}: {e}")
            raise

    def _resolve_dependencies(self):
        sorted_plugins = []
        visited = set()

        def visit(name: str):
            if name in visited:
                return
            visited.add(name)
            plugin = self.loaded.get(name)
            if plugin and hasattr(plugin, "depends_on"):
                for dep in plugin.depends_on:
                    visit(dep)
            sorted_plugins.append(name)

        for name in self.loaded:
            visit(name)

        plugin_registry.set_order(sorted_plugins)


plugin_loader = PluginLoader()