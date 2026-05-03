# tests/agents/test_executor.py

from packages.core.agents.executor import executor


def test_executor_handles_empty_plan():
    result = executor.execute({"steps": []})
    assert isinstance(result, list)