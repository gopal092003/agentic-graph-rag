# packages/core/orchestrator/strategy.py

from typing import Dict, Any


class RetrievalStrategy:
    """
    Determines high-level retrieval strategy based on intent.
    """

    def select(self, intent: Dict[str, Any]) -> Dict[str, Any]:
        query_type = intent.get("type", "simple")

        if query_type == "simple":
            return {"mode": "vector"}

        if query_type == "filter":
            return {"mode": "filter"}

        if query_type == "multi_hop":
            return {"mode": "graph"}

        if query_type == "complex":
            return {"mode": "hybrid"}

        return {"mode": "vector"}


# Singleton
retrieval_strategy = RetrievalStrategy()