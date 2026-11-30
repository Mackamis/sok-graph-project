from api.operations import SearchOperation
from api.operations import FilterOperation


def test_search_by_attribute_value(sample_graph):
    operation = SearchOperation("John")

    result = operation.apply(sample_graph)

    assert set(result.nodes.keys()) == {1, 4}


def test_search_by_attribute_name(sample_graph):
    operation = SearchOperation("sal")

    result = operation.apply(sample_graph)

    assert set(result.nodes.keys()) == {1, 2, 3, 4}


def test_search_is_case_insensitive(sample_graph):
    operation = SearchOperation("jOhN")

    result = operation.apply(sample_graph)

    assert set(result.nodes.keys()) == {1, 4}


def test_search_returns_empty_graph_when_no_match(sample_graph):
    operation = SearchOperation("NonExistent")

    result = operation.apply(sample_graph)

    assert len(result.nodes) == 0
    assert len(result.edges) == 0


def test_empty_search_returns_all_nodes(sample_graph):
    operation = SearchOperation("")

    result = operation.apply(sample_graph)

    assert set(result.nodes.keys()) == {1, 2, 3, 4}


def test_search_does_not_modify_original_graph(sample_graph):
    original_node_count = len(sample_graph.nodes)
    original_edge_count = len(sample_graph.edges)

    operation = SearchOperation("John")
    result = operation.apply(sample_graph)

    assert len(sample_graph.nodes) == original_node_count
    assert len(sample_graph.edges) == original_edge_count

    assert result is not sample_graph


def test_search_returns_induced_subgraph(sample_graph):
    operation = SearchOperation("age")

    result = operation.apply(sample_graph)

    # All four nodes match.
    assert len(result.nodes) == 4

    # All original edges are preserved.
    assert len(result.edges) == 3

def test_successive_search_and_filter(sample_graph):
    # G1 -> G2
    first_operation = FilterOperation("age >= 18")
    graph2 = first_operation.apply(sample_graph)

    assert set(graph2.nodes.keys()) == {1, 3, 4}

    # G2 -> G3
    second_operation = SearchOperation("John")
    graph3 = second_operation.apply(graph2)

    assert set(graph3.nodes.keys()) == {1, 4}

    # G3 -> G4
    third_operation = FilterOperation("salary > 50000")
    graph4 = third_operation.apply(graph3)

    assert set(graph4.nodes.keys()) == {4}

    # Previous graphs remain unchanged.
    assert set(sample_graph.nodes.keys()) == {1, 2, 3, 4}
    assert set(graph2.nodes.keys()) == {1, 3, 4}
    assert set(graph3.nodes.keys()) == {1, 4}
