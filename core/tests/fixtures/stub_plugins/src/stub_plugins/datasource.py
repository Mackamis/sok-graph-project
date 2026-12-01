"""Stub data source plugin for integration testing."""

from api.model import Graph
from api.plugins import DataSourcePlugin


class StubDataSource(DataSourcePlugin):
    """Returns an empty graph for testing."""

    def name(self) -> str:
        return "Stub Data Source"

    def identifier(self) -> str:
        return "stub_source"

    def load(self, **kwargs) -> Graph:
        return Graph()
