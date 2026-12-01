"""Interface for plugins that visualize graph data."""

from abc import abstractmethod

from api.model import Graph
from .base import Plugin


class VisualizerPlugin(Plugin):
    """Abstract base class for graph visualzier plugins."""

    @abstractmethod
    def render(self, graph: Graph) -> str:
        """
        Render a graph as HTML.

        Args:
            graph: The Graph object to visualize.

        Returns:
            An HTML string representing the graph.
        """
        pass
