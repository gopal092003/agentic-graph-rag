# packages/core/orchestrator/execution_plan.py

from typing import Dict, Any, List


class ExecutionPlan:
    """
    Structured execution plan wrapper.
    """

    def __init__(self, steps: List[Dict[str, Any]]) -> None:
        self.steps = steps or []

    @classmethod
    def from_router(cls, routed: Dict[str, Any], query: str) -> "ExecutionPlan":
        """
        Build simple plan from router decision.
        """
        tool = routed.get("tool", "vector")

        step = {
            "tool": tool,
            "input": {
                "query": query,
            },
        }

        return cls(steps=[step])

    @classmethod
    def from_planner(cls, plan: Dict[str, Any]) -> "ExecutionPlan":
        """
        Build from LLM planner output.
        """
        return cls(steps=plan.get("steps", []))

    def to_dict(self) -> Dict[str, Any]:
        return {"steps": self.steps}