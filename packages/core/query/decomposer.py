# packages/core/query/decomposer.py

from typing import Dict, List


class QueryDecomposer:
    """
    Breaks complex queries into sub-queries for multi-step reasoning.
    """

    def __init__(self, max_steps: int = 5) -> None:
        self.max_steps = max_steps

    def decompose(self, parsed_query: Dict, intent: Dict) -> List[Dict]:
        """
        Returns list of sub-queries.
        """
        query = parsed_query.get("original", "")
        entities = parsed_query.get("entities", [])

        # Simple case → single step
        if intent.get("type") == "simple":
            return [{"query": query}]

        steps: List[Dict] = []

        # Multi-hop heuristic: break by entities
        for entity in entities:
            steps.append({"query": f"{entity}", "focus": entity})

            if len(steps) >= self.max_steps:
                break

        if not steps:
            steps.append({"query": query})

        return steps


query_decomposer = QueryDecomposer()