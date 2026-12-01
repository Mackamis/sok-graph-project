import pytest
from datetime import date

from api.operations import FilterOperation
from api.exceptions import InvalidAttributeTypeError


@pytest.mark.parametrize(
    "query, expected_ids",
    [
        ("age == 25", {1}),
        ("age > 25", {3, 4}),
        ("age >= 35", {3, 4}),
        ("age < 25", {2}),
        ("age <= 25", {1, 2}),
        ("age != 25", {2, 3, 4}),
    ]
)
def test_integer_comparisons(sample_graph, query, expected_ids):
    operation = FilterOperation(query)

    result = operation.apply(sample_graph)

    assert set(result.nodes.keys()) == expected_ids


@pytest.mark.parametrize(
    "query, expected_ids",
    [
        ("salary == 45000.0", {1}),
        ("salary > 45000.0", {3, 4}),
        ("salary >= 65000.0", {3, 4}),
        ("salary < 45000.0", {2}),
        ("salary <= 25000.0", {2}),
        ("salary != 45000.0", {2, 3, 4}),
    ]
)
def test_float_comparisons(sample_graph, query, expected_ids):
    operation = FilterOperation(query)

    result = operation.apply(sample_graph)

    assert set(result.nodes.keys()) == expected_ids


@pytest.mark.parametrize(
    "query, expected_ids",
    [
        ("birth_date == 2001-05-10", {1}),
        ("birth_date > 2000-01-01", {1, 2}),
        ("birth_date >= 2009-03-15", {2}),
        ("birth_date < 2000-01-01", {3, 4}),
    ]
)
def test_date_comparisons(sample_graph, query, expected_ids):
    operation = FilterOperation(query)

    result = operation.apply(sample_graph)

    assert set(result.nodes.keys()) == expected_ids


def test_string_equality(sample_graph):
    operation = FilterOperation("city == Belgrade")

    result = operation.apply(sample_graph)

    assert set(result.nodes.keys()) == {1, 3}


def test_string_inequality(sample_graph):
    operation = FilterOperation("city != Belgrade")

    result = operation.apply(sample_graph)

    assert set(result.nodes.keys()) == {2, 4}


def test_filter_with_quoted_string(sample_graph):
    operation = FilterOperation('name == "John Smith"')

    result = operation.apply(sample_graph)

    assert set(result.nodes.keys()) == {1}


def test_filter_ignores_nodes_without_attribute(sample_graph):
    operation = FilterOperation("height > 180")

    result = operation.apply(sample_graph)

    assert len(result.nodes) == 0


def test_filter_invalid_integer_type(sample_graph):
    operation = FilterOperation("age >= abc")

    with pytest.raises(InvalidAttributeTypeError):
        operation.apply(sample_graph)


def test_filter_invalid_float_type(sample_graph):
    operation = FilterOperation("salary > abc")

    with pytest.raises(InvalidAttributeTypeError):
        operation.apply(sample_graph)


def test_filter_invalid_date_type(sample_graph):
    operation = FilterOperation("birth_date >= not-a-date")

    with pytest.raises(InvalidAttributeTypeError):
        operation.apply(sample_graph)


@pytest.mark.parametrize(
    "query",
    [
        "age >> 18",
        "age >=",
        "age",
        "",
    ]
)
def test_invalid_filter_format(query):
    with pytest.raises(ValueError):
        FilterOperation(query)


def test_filter_does_not_modify_original_graph(sample_graph):
    original_node_count = len(sample_graph.nodes)
    original_edge_count = len(sample_graph.edges)

    operation = FilterOperation("age >= 25")
    result = operation.apply(sample_graph)

    assert len(sample_graph.nodes) == original_node_count
    assert len(sample_graph.edges) == original_edge_count

    assert result is not sample_graph


def test_filter_returns_induced_subgraph(sample_graph):
    operation = FilterOperation("age >= 35")

    result = operation.apply(sample_graph)

    assert set(result.nodes.keys()) == {3, 4}
    assert set(result.edges.keys()) == {3}
