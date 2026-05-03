# packages/core/agents/executor.py

from typing import Dict, Any, List

from packages.core.retrieval.vector import vector_retriever
from packages.core.retrieval.graph import graph_retriever
from packages.core.retrieval.filters import filter_retriever
from packages.core.retrieval.hybrid import hybrid_retriever
from packages.core.retrieval.optimizer import retrieval_optimizer

from packages.core.agents.memory import agent_memory
from packages.core.agents.budget import budget_manager
from packages.core.agents.guardrails import guardrails


class Executor:
    """
    Executes plan steps using retrieval tools.
    """

    def execute(self, plan: Dict[str, Any]) -> List[Dict[str, Any]]:
        results: List[Dict[str, Any]] = []

        guardrails.validate_plan(plan)

        for step in plan.get("steps", []):
            if not budget_manager.can_continue():
                break

            optimized = retrieval_optimizer.optimize(step)

            tool = optimized.get("tool")
            input_data = optimized.get("input", {})

            step_result = []

            if tool == "vector":
                step_result = vector_retriever.search(
                    query=input_data.get("query", ""),
                    top_k=input_data.get("top_k", 10),
                )

            elif tool == "graph":
                step_result = graph_retriever.traverse(
                    source_label=input_data.get("source", ""),
                    relationship=input_data.get("relationship", ""),
                    target_label=input_data.get("target", ""),
                    limit=input_data.get("limit", 10),
                )

            elif tool == "filter":
                step_result = filter_retriever.filter(
                    label=input_data.get("label", ""),
                    filters=input_data.get("filters", {}),
                    limit=input_data.get("limit", 10),
                )

            elif tool == "hybrid":
                step_result = hybrid_retriever.search(
                    query=input_data.get("query", ""),
                    label=input_data.get("label"),
                    filters=input_data.get("filters"),
                    top_k=input_data.get("top_k", 10),
                )

            guardrails.validate_output(step_result)

            agent_memory.add(
                {
                    "step": step,
                    "result_count": len(step_result),
                }
            )

            results.extend(step_result)
            budget_manager.consume_step()

        return results


# Singleton
executor = Executor()