# packages/ontology/migration.py

from typing import Dict, Any

from packages.graph.neo4j_client import neo4j_client


class OntologyMigration:
    """
    Applies ontology changes to graph.
    """

    def apply(self, changes: Dict[str, Any]) -> None:
        added = changes.get("added_entities", [])

        for label in added:
            query = f"CREATE CONSTRAINT IF NOT EXISTS FOR (n:{label}) REQUIRE n.id IS UNIQUE"
            neo4j_client.run_write(query)

        # NOTE: removal is intentionally not destructive


# Singleton
ontology_migration = OntologyMigration()