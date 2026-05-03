# packages/core/agents/guardrails.py

from typing import Dict, Any

from packages.llm.validator import validate_cypher, LLMValidationError


class Guardrails:
    """
    Safety checks for agent outputs.
    """

    def validate_plan(self, plan: Dict[str, Any]) -> None:
        if not isinstance(plan, dict) or "steps" not in plan:
            raise ValueError("Invalid execution plan")

    def validate_cypher(self, query: str) -> None:
        try:
            validate_cypher(query)
        except LLMValidationError as e:
            raise ValueError(f"Unsafe Cypher query: {e}")

    def validate_output(self, output: Any) -> None:
        if output is None:
            raise ValueError("Empty execution result")


# Singleton
guardrails = Guardrails()