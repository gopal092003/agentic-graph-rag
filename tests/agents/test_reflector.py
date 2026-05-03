# tests/agents/test_reflector.py

from packages.core.agents.reflector import reflector


def test_reflector_output():
    results = [{"score": 0.8}, {"score": 0.6}]
    reflection = reflector.reflect(results)

    assert "confidence" in reflection
    assert "needs_refinement" in reflection