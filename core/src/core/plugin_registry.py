"""Registry for managing avaliable plugins."""

from importlib.metadata import entry_points

from api.plugins import Plugin, DataSourcePlugin, VisualizerPlugin


class PluginRegistry:
    """Stores and provides access to registered plugins."""

    def __init__(self):
        self._plugins: dict[str, Plugin] = {}

    def discover(self) -> None:
        """Discover and register installed plugins."""

        groups = {
            "sok_graph.datasources": DataSourcePlugin,
            "sok_graph.visualizers": VisualizerPlugin,
        }

        for group, expected_type in groups.items():
            for ep in entry_points(group=group):
                plugin_class = ep.load()
                plugin = plugin_class()

                if not isinstance(plugin, expected_type):
                    raise TypeError(
                        f"Plugin '{ep.name}' must be a {expected_type.__name__}"
                    )

                self.register(plugin)

    def register(self, plugin: Plugin) -> None:
        """Register a plugin using its unique identifier."""
        if not isinstance(plugin, Plugin):
            raise TypeError("Expected a Plugin instance")
        identifier = plugin.identifier()

        if not isinstance(identifier, str) or not identifier.strip():
            raise ValueError("Plugin identifier must be a non-empty string")

        if identifier in self._plugins:
            raise ValueError(f"Plugin '{identifier}' is already registered")
        self._plugins[identifier] = plugin

    def get(self, identifier: str) -> Plugin:
        """Return a plugin by its identifier."""
        return self._plugins[identifier]

    def list_plugins(self) -> list[Plugin]:
        """Return all registered plugins."""
        return list(self._plugins.values())
