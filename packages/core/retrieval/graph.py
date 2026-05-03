# packages/core/retrieval/graph.py

from typing import List, Dict, Any, Optional

from packages.graph.neo4j_client import neo4j_client
from packages.graph.queries import build_relationship_query


class GraphRetriever:
    """
    Performs graph traversal queries.
    """

    def traverse(
        self,
        source_label: str,
        relationship: str,
        target_label: str,
        limit: int = 10,
    ) -> List[Dict[str, Any]]:
        query = build_relationship_query(
            source_label=source_label,
            rel_type=relationship,
            target_label=target_label,
            limit=limit,
        )

        results = neo4j_client.run_query(query)

        return [
            {
                "source": r.get("a"),
                "relationship": r.get("r"),
                "target": r.get("b"),
                "type": "graph",
            }
            for r in results
        ]

    def get_neighbors(
        self,
        node_id: str,
        limit: int = 10,
    ) -> List[Dict[str, Any]]:
        query = f"""
        MATCH (n)-[r]-(m)
        WHERE n.id = '{node_id}'
        RETURN n, r, m
        LIMIT {limit}
        """

        results = neo4j_client.run_query(query)

        return [
            {
                "node": r.get("n"),
                "relationship": r.get("r"),
                "neighbor": r.get("m"),
                "type": "graph",
            }
            for r in results
        ]


graph_retriever = GraphRetriever()