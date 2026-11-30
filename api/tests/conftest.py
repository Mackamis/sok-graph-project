import pytest
from datetime import date

from api.model import Graph, Node, Edge


@pytest.fixture
def sample_graph():
    graph = Graph(directed=True)

    graph.add_node(Node(1, {
        "name": "John Smith",
        "age": 25,
        "salary": 45000.0,
        "birth_date": date(2001, 5, 10),
        "city": "Belgrade"
    }))

    graph.add_node(Node(2, {
        "name": "Jane Doe",
        "age": 17,
        "salary": 25000.0,
        "birth_date": date(2009, 3, 15),
        "city": "Novi Sad"
    }))

    graph.add_node(Node(3, {
        "name": "Jonathan Brown",
        "age": 35,
        "salary": 65000.0,
        "birth_date": date(1991, 8, 20),
        "city": "Belgrade"
    }))

    graph.add_node(Node(4, {
        "name": "Alice Johnson",
        "age": 42,
        "salary": 80000.0,
        "birth_date": date(1984, 12, 1),
        "city": "Nis"
    }))

    graph.add_edge(Edge(1, 1, 2))
    graph.add_edge(Edge(2, 2, 3))
    graph.add_edge(Edge(3, 3, 4))

    return graph
