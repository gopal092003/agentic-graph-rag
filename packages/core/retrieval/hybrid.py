# packages/core/retrieval/hybrid.py

from typing import List, Dict, Any, Optional

from packages.core.retrieval.vector import vector_retriever
from packages.core.retrieval.graph import graph_retriever
from packages.core.retrieval.filters import filter_retriever


class HybridRetriever:
    """
    Combines vector, graph, and filter retrieval.
    """

    def search(
        self,
        query: str,
        label: Optional[str] = None,
        filters: Optional[Dict[str, Any]] = None,
        top_k: int = 10,
    ) -> List[Dict[str, Any]]:
        results: List[Dict[str, Any]] = []

        # Vector search
        vector_results = vector_retriever.search(query, top_k=top_k)

        # Filter search
        filter_results = []
        if label:
            filter_results = filter_retriever.filter(
                label=label,
                filters=filters,
                limit=top_k,
            )

        # Merge
        results.extend(vector_results)
        results.extend(filter_results)

        # Simple deduplication by node id
        seen = set()
        unique = []

        for r in results:
            node = r.get("node")
            node_id = node.get("id") if node else None

            if node_id and node_id not in seen:
                seen.add(node_id)
                unique.append(r)

        return unique[:top_k]


hybrid_retriever = HybridRetriever()