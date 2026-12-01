"""Stub visualizer plugin for integration testing."""

from api.model import Graph
from api.plugins import VisualizerPlugin


class StubVisualizer(VisualizerPlugin):
    """Renders node names from the received graph."""

    def name(self) -> str:
        return "Stub Visualizer"

    def identifier(self) -> str:
        return "stub_visualizer"

    def render(self, graph: Graph) -> str:
        names = [
            node.attributes["name"]
            for node in graph.nodes.values()
        ]

        return f"<div>{' and '.join(names)}</div>"
