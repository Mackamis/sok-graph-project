import pytest

from api.model import Graph
from api.plugins import Plugin, DataSourcePlugin, VisualizerPlugin
from core.plugin_registry import PluginRegistry


class StubPlugin(Plugin):
    """A simple plugin used for testing."""

    def name(self) -> str:
        return "Test Plugin"

    def identifier(self) -> str:
        return "test_plugin"


class StubDataSource(DataSourcePlugin):
    """A simple data source plugin used for testing."""

    def name(self) -> str:
        return "Stub Data Source"

    def identifier(self) -> str:
        return "stub_source"

    def load(self, **kwargs) -> Graph:
        return Graph()


class StubVisualizer(VisualizerPlugin):
    """A simple visualizer used for testing."""

    def name(self) -> str:
        return "Stub Visualizer"

    def identifier(self) -> str:
        return "stub_visualizer"

    def render(self, graph: Graph) -> str:
        return "<div>Test graph</div>"


def test_register_and_get():
    registry = PluginRegistry()
    plugin = StubPlugin()

    registry.register(plugin)

    assert registry.get("test_plugin") is plugin


def test_list_plugins():
    registry = PluginRegistry()
    plugin = StubPlugin()

    registry.register(plugin)

    assert registry.list_plugins() == [plugin]


def test_register_invalid_plugin():
    registry = PluginRegistry()

    with pytest.raises(TypeError):
        registry.register(object())


def test_register_empty_identifier():
    registry = PluginRegistry()

    class EmptyIdentifierPlugin(StubPlugin):
        def identifier(self) -> str:
            return ""

    with pytest.raises(ValueError):
        registry.register(EmptyIdentifierPlugin())


def test_register_duplicate_identifier():
    registry = PluginRegistry()

    registry.register(StubPlugin())

    with pytest.raises(ValueError):
        registry.register(StubPlugin())


def test_discover_wrong_plugin_type(monkeypatch):
    class FakeEntryPoint:
        name = "stub_visualizer"

        def load(self):
            return StubVisualizer

    def fake_entry_points(*, group):
        if group == "sok_graph.datasources":
            return [FakeEntryPoint()]
        return []

    monkeypatch.setattr(
        "core.plugin_registry.entry_points",
        fake_entry_points
    )

    registry = PluginRegistry()

    with pytest.raises(TypeError, match="DataSourcePlugin"):
        registry.discover()

    assert registry.list_plugins() == []



