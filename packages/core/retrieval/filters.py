# packages/core/retrieval/filters.py

from typing import Dict, Any, List, Optional

from packages.graph.neo4j_client import neo4j_client
from packages.graph.queries import build_match_query


class FilterRetriever:
    """
    Performs structured filtering over graph nodes.
    """

    def filter(
        self,
        label: str,
        filters: Optional[Dict[str, Any]] = None,
        limit: int = 10,
    ) -> List[Dict[str, Any]]:
        query = build_match_query(
            label=label,
            filters=filters,
            limit=limit,
        )

        results = neo4j_client.run_query(query)

        return [
            {
                "node": r.get("n"),
                "type": "filter",
            }
            for r in results
        ]


filter_retriever = FilterRetriever()