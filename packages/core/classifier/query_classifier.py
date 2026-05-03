# packages/core/classifier/query_classifier.py

from typing import Dict


class QueryClassifier:
    """
    Lightweight rule-based query classifier.
    Used for fast pre-routing before invoking LLM agents.
    """

    GRAPH_KEYWORDS = {
        "relationship",
        "related",
        "connection",
        "connected",
        "who works with",
        "who reports to",
        "depends on",
    }

    FILTER_KEYWORDS = {
        "after",
        "before",
        "between",
        "greater than",
        "less than",
        "equals",
        "in",
        "on",
        "date",
        "year",
    }

    MULTI_HOP_KEYWORDS = {
        "and then",
        "then",
        "after that",
        "step",
        "process",
        "chain",
        "path",
    }

    def classify(self, query: str) -> Dict[str, str]:
        """
        Classify query into type + complexity.

        Returns:
        {
            "type": "simple|complex|multi_hop|filter",
            "complexity": "low|medium|high"
        }
        """
        if not query or not query.strip():
            return {"type": "simple", "complexity": "low"}

        q = query.lower()

        # --- Detect type ---
        query_type = "simple"

        if any(k in q for k in self.MULTI_HOP_KEYWORDS):
            query_type = "multi_hop"
        elif any(k in q for k in self.GRAPH_KEYWORDS):
            query_type = "complex"
        elif any(k in q for k in self.FILTER_KEYWORDS):
            query_type = "filter"

        # --- Detect complexity ---
        length = len(q.split())

        if query_type == "multi_hop":
            complexity = "high"
        elif length > 20:
            complexity = "medium"
        else:
            complexity = "low"

        return {
            "type": query_type,
            "complexity": complexity,
        }


# Singleton
query_classifier = QueryClassifier()