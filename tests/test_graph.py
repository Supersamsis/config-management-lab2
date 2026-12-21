from src.graph import (
    build_graph,
    find_reverse_dependencies,
    parse_test_graph,
)


def test_parse_test_graph(tmp_path):
    file = tmp_path / "graph.txt"
    file.write_text("A: B, C\nB: D\nC:\n", encoding="utf-8")

    graph = parse_test_graph(str(file))

    assert graph == {"A": ["B", "C"], "B": ["D"], "C": []}


def test_build_graph():
    test_graph = {"A": ["B", "C"], "B": ["D"], "C": []}

    result = build_graph("A", test_graph=test_graph)

    assert result == {
        "B": {"D": {}},
        "C": {},
    }


def test_build_graph_detects_cycle():
    test_graph = {"A": ["B"], "B": ["A"]}

    result = build_graph("A", test_graph=test_graph)

    assert result == {"B": {"A": {"__cycle__": "A"}}}


def test_build_graph_filters_package():
    test_graph = {"A": ["B", "C"], "B": [], "C": []}

    result = build_graph(
        "A",
        test_graph=test_graph,
        filter_str="B",
    )

    assert result == {
        "B": {"__filtered__": "B"},
        "C": {},
    }


def test_reverse_dependencies():
    tree = {"A": {"B": {"C": {}}}}

    result = find_reverse_dependencies(tree, "C")

    assert result == ["A", "B"]
