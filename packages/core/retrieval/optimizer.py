# packages/core/retrieval/optimizer.py

from typing import Dict, Any


class RetrievalOptimizer:
    """
    Optimizes retrieval parameters before execution.
    """

    def optimize(self, plan_step: Dict[str, Any]) -> Dict[str, Any]:
        """
        Adjusts plan step inputs for performance.
        """
        tool = plan_step.get("tool")
        input_data = plan_step.get("input", {})

        # Ensure top_k bounds
        top_k = input_data.get("top_k", 10)

        if top_k > 50:
            top_k = 50
        elif top_k <= 0:
            top_k = 10

        input_data["top_k"] = top_k

        # Add defaults
        if tool == "vector" and "query" not in input_data:
            input_data["query"] = ""

        if tool == "graph":
            input_data.setdefault("limit", top_k)

        if tool == "filter":
            input_data.setdefault("limit", top_k)

        return {
            "tool": tool,
            "input": input_data,
        }


retrieval_optimizer = RetrievalOptimizer()