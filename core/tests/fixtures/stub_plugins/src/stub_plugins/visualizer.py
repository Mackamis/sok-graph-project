"""Stub visualizer plugin for integration testing."""

from api.model import Graph
from api.plugins import VisualizerPlugin


class StubVisualizer(VisualizerPlugin):
    """Returns a predefined HTML string."""

    def name(self) -> str:
        return "Stub Visualizer"

    def identifier(self) -> str:
        return "stub_visualizer"

    def render(self, graph: Graph) -> str:
        return "<div>Stub graph visualization</div>"
