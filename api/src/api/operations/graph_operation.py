from abc import ABC, abstractmethod

from ..model import Graph, Node

class GraphOperation(ABC):
    """
    Base class for graph operations.
    Template method used for implementation of search and filter operations.
    """

    def apply(self, graph: Graph) -> Graph:
        matching_ids = [
            node.id
            for node in graph.nodes.values()
            if self.matches(node)
        ]

        return graph.subgraph(matching_ids)

    @abstractmethod
    def matches(self, node: Node) -> bool:
        """Determine whether a node satisfies the operation."""
        pass
