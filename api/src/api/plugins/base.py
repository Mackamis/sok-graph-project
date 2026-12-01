from abc import ABC, abstractmethod


class Plugin(ABC):

    @abstractmethod
    def name(self) -> str:
        """Return the display name of the plugin."""
        pass

    @abstractmethod
    def identifier(self) -> str:
        """Return the unique identifier of the plugin."""
        pass
