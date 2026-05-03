# tests/retrieval/test_graph.py

from packages.core.retrieval.graph import graph_retriever


def test_graph_empty_traverse():
    results = graph_retriever.traverse("", "", "")
    assert isinstance(results, list)