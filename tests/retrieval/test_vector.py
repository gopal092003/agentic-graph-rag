# tests/retrieval/test_vector.py

from packages.core.retrieval.vector import vector_retriever


def test_vector_empty_query():
    results = vector_retriever.search("")
    assert results == []