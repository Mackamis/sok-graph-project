"""Interface for plugins that load graph data."""

from abc import abstractmethod
from typing import Any

from api.model import Graph
from .base import Plugin


class DataSourcePlugin(Plugin):
    """Abstract base class for graph data source plugins."""

    @abstractmethod
    def load(self, **kwargs: Any) -> Graph:
        """
        Load graph data from a source.

        Args:
            **kwargs: Source-specific loading parameters.
                For example, path="data.json" for a file,
                or url="https://example.com/api" and token="abc123"
                for a remote API.

        Returns:
            A Graph object containing the loaded data.
        """
        pass
