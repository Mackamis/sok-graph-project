"""Base interface shared by all plugins."""

from abc import ABC, abstractmethod


class Plugin(ABC):
    """Abstract base class for all plugin types"""

    @abstractmethod
    def name(self) -> str:
        """Return the didplay name of the plugin."""
        pass

    @abstractmethod
    def identifier(self) -> str:
        """Return the unique identifier of the plugin."""
        pass
