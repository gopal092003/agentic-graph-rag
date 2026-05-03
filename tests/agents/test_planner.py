# tests/agents/test_planner.py

from packages.core.agents.planner import planner


def test_planner_returns_steps():
    query = "Find employees of CompanyX"
    plan = planner.plan(query)

    assert isinstance(plan, dict)
    assert "steps" in plan
    assert isinstance(plan["steps"], list)