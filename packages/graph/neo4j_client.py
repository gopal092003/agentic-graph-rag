# packages/graph/neo4j_client.py

from typing import Any, Dict, List, Optional

from neo4j import GraphDatabase, Driver, Session

from packages.config.env import get_settings

_settings = get_settings()


class Neo4jClient:
    """
    Neo4j Aura client wrapper.
    """

    def __init__(self) -> None:
        self._driver: Optional[Driver] = None

    def connect(self) -> Driver:
        if self._driver is None:
            self._driver = GraphDatabase.driver(
                _settings.NEO4J_URI,
                auth=(
                    _settings.NEO4J_USERNAME,
                    _settings.NEO4J_PASSWORD,
                ),
            )
        return self._driver

    @property
    def driver(self) -> Driver:
        return self.connect()

    def close(self) -> None:
        if self._driver:
            self._driver.close()
            self._driver = None

    # --- Query Execution ---

    def run_query(
        self,
        query: str,
        parameters: Optional[Dict[str, Any]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Execute Cypher query and return list of dict records.
        """
        with self.driver.session() as session:  # type: Session
            result = session.run(query, parameters or {})
            return [record.data() for record in result]

    def run_write(
        self,
        query: str,
        parameters: Optional[Dict[str, Any]] = None,
    ) -> None:
        """
        Execute write transaction.
        """
        with self.driver.session() as session:
            session.execute_write(
                lambda tx: tx.run(query, parameters or {})
            )


# Singleton
neo4j_client = Neo4jClient()