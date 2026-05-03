# tests/retrieval/test_hybrid.py

from packages.core.retrieval.hybrid import hybrid_retriever


def test_hybrid_empty():
    results = hybrid_retriever.search("")
    assert isinstance(results, list)