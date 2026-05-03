# apps/api-service/app/dependencies/db.py

from typing import Generator

from packages.graph.neo4j_client import neo4j_client
from packages.cache.redis_client import redis_client


def get_neo4j():
    """
    Dependency to provide Neo4j client.
    Ensures connection is initialized.
    """
    driver = neo4j_client.driver
    try:
        yield neo4j_client
    finally:
        # Do not close driver here (shared singleton)
        pass


def get_redis():
    """
    Dependency to provide Redis client.
    """
    client = redis_client.client
    try:
        yield redis_client
    finally:
        # Shared connection, no teardown
        pass