# tests/graph/test_neo4j.py

from packages.graph.neo4j_client import neo4j_client


def test_connection():
    driver = neo4j_client.driver
    assert driver is not None