# packages/core/orchestrator/router.py

from typing import Dict, Any

from packages.core.classifier.query_classifier import query_classifier


class Router:
    """
    Fast rule-based router before LLM planning.
    """

    def route(self, query: str) -> Dict[str, Any]:
        classification = query_classifier.classify(query)

        query_type = classification.get("type", "simple")

        if query_type == "simple":
            tool = "vector"
        elif query_type == "filter":
            tool = "filter"
        elif query_type == "multi_hop":
            tool = "graph"
        else:
            tool = "hybrid"

        return {
            "tool": tool,
            "classification": classification,
        }


# Singleton
router = Router()