# scripts/seed_graph.py

from packages.graph.neo4j_client import neo4j_client
from packages.utils.helpers import generate_uuid

def seed():
    nodes = ["Alice", "Bob", "CompanyX"]

    for name in nodes:
        neo4j_client.run_write(
            """
            MERGE (n:Entity {name: $name})
            ON CREATE SET n.id = $id
            """,
            {"name": name, "id": generate_uuid()},
        )

    # Relationships
    neo4j_client.run_write(
        """
        MATCH (a:Entity {name: "Alice"}), (b:Entity {name: "CompanyX"})
        MERGE (a)-[:WORKS_FOR]->(b)
        """
    )

    neo4j_client.run_write(
        """
        MATCH (a:Entity {name: "Bob"}), (b:Entity {name: "CompanyX"})
        MERGE (a)-[:WORKS_FOR]->(b)
        """
    )

    print("Graph seeded successfully")


if __name__ == "__main__":
    seed()