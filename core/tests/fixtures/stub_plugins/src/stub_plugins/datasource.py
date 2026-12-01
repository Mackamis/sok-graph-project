"""Stub data source plugin for integration testing."""

from api.model import Graph, Node
from api.plugins import DataSourcePlugin


class StubDataSource(DataSourcePlugin):
    """Returns a sample graph for testing."""

    def name(self) -> str:
        return "Stub Data Source"

    def identifier(self) -> str:
        return "stub_source"

    def load(self, **kwargs) -> Graph:
        graph = Graph()

        graph.add_node(Node(1, {"name": "Alice"}))
        graph.add_node(Node(2, {"name": "Bob"}))

        return graph
