from datetime import date
from operator import eq, gt, ge, lt, le, ne
import re

from ..model import Node
from ..exceptions import InvalidAttributeTypeError

from .graph_operation import GraphOperation

class FilterOperation(GraphOperation):
    """Filter nodes using an attribute, comparator and value."""

    COMPARATORS = {
        "==": eq,
        ">": gt,
        ">=": ge,
        "<": lt,
        "<=": le,
        "!=": ne,
    }

    FILTER_PATTERN = re.compile(
        r"^\s*(\S+)\s*(==|>=|<=|!=|>|<)\s*(.*?)\s*$"
    )

    def __init__(self, query: str):
        match = self.FILTER_PATTERN.fullmatch(query)

        if match is None:
            raise ValueError(
                "Invalid filter format. Expected: "
                "<attribute> <comparator> <value>"
            )

        self.attribute = match.group(1)
        self.comparator = match.group(2)
        self.raw_value = match.group(3)

        if not self.raw_value:
            raise ValueError("Filter value cannot be empty.")

        if self.raw_value[0] in "<>!=":
            raise ValueError("Invalid comparator.")

        # Support quoted string values.
        if (
            len(self.raw_value) >= 2
            and self.raw_value[0] == self.raw_value[-1]
            and self.raw_value[0] in ("'", '"')
        ):
            self.raw_value = self.raw_value[1:-1]

    @staticmethod
    def convert_value(value: str, target_type: type):
        """Convert the filter value to the attribute's type."""

        try:
            if target_type is int:
                return int(value)

            if target_type is float:
                return float(value)

            if target_type is str:
                return value

            if target_type is date:
                return date.fromisoformat(value)

        except (ValueError, TypeError, OverflowError) as error:
            raise InvalidAttributeTypeError(
                f"Invalid value {value!r}. Expected "
                f"{target_type.__name__}."
            ) from error

        raise InvalidAttributeTypeError(
            f"Unsupported attribute type: {target_type.__name__}"
        )

    def matches(self, node: Node) -> bool:
        attributes = node.attributes

        # Nodes without the requested attribute are excluded.
        if self.attribute not in attributes:
            return False

        attribute_value = attributes[self.attribute]

        filter_value = self.convert_value(
            self.raw_value,
            type(attribute_value)
        )

        comparator = self.COMPARATORS[self.comparator]

        return comparator(attribute_value, filter_value)
