# packages/core/agents/planner.py

from typing import Dict, Any

from packages.llm.client import llm_client
from packages.llm.parser import extract_text, safe_parse_json
from packages.llm.validator import validate_plan
from packages.utils.helpers import remove_none_values


class Planner:
    """
    Generates execution plans using LLM.
    """

    def plan(self, query: str) -> Dict[str, Any]:
        prompt = [
            {
                "role": "system",
                "content": "You are an AI planner. Return only JSON.",
            },
            {
                "role": "user",
                "content": f"Create a plan for query: {query}",
            },
        ]

        response = llm_client.chat(prompt)
        text = extract_text(response)

        plan = safe_parse_json(text, default={"steps": []})

        validate_plan(plan)

        # Clean inputs
        for step in plan.get("steps", []):
            step["input"] = remove_none_values(step.get("input", {}))

        return plan


# Singleton
planner = Planner()