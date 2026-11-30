from ..model import Node

from .graph_operation import GraphOperation

class SearchOperation(GraphOperation):
    """
    Search attribute names and values using substring matching.
    Search is case insensitive operation.
    """

    def __init__(self, query: str):
        self.query = query.casefold()

    def matches(self, node: Node) -> bool:
        if not self.query:
            return True

        for key, value in node.attributes.items():
            if self.query in key.casefold():
                return True

            if self.query in str(value).casefold():
                return True

        return False


