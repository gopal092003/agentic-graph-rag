# packages/core/agents/reflector.py

from typing import List, Dict, Any

from packages.core.evaluation.confidence import confidence_scorer
from packages.observability.logger import get_logger

_logger = get_logger("agents.reflector")


class Reflector:
    """
    Evaluates results and decides if refinement is needed.
    """

    def reflect(self, results: List[Dict[str, Any]]) -> Dict[str, Any]:
        confidence = confidence_scorer.score(results)

        decision = {
            "confidence": confidence,
            "needs_refinement": confidence < 0.5,
        }

        _logger.info(f"Reflection result: {decision}")

        return decision


# Singleton
reflector = Reflector()