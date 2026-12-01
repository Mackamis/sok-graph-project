from api.model import Graph
from api.plugins import DataSourcePlugin, VisualizerPlugin
from core.plugin_registry import PluginRegistry


def test_plugin_discovery_and_communication():
    registry = PluginRegistry()
    registry.discover()

    source = registry.get("stub_source")
    visualizer = registry.get("stub_visualizer")

    assert isinstance(source, DataSourcePlugin)
    assert isinstance(visualizer, VisualizerPlugin)

    graph = source.load()
    assert isinstance(graph, Graph)

    result = visualizer.render(graph)
    assert result == "<div>Stub graph visualization</div>"