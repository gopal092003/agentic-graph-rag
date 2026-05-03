# packages/core/ranking/scoring.py

from typing import Dict, Any


def normalize_score(score: float, min_score: float = 0.0, max_score: float = 1.0) -> float:
    """
    Clamp and normalize score into [0, 1].
    """
    if score is None:
        return 0.0
    if max_score == min_score:
        return 0.0
    return max(0.0, min(1.0, (score - min_score) / (max_score - min_score)))


def score_result(result: Dict[str, Any]) -> float:
    """
    Compute a unified score for a retrieval result.

    Expected result format:
    {
        "score": float (optional),
        "type": "vector|graph|filter|hybrid"
    }
    """
    base_score = float(result.get("score", 0.0))
    result_type = result.get("type", "vector")

    # Type-based weighting (can be tuned)
    if result_type == "vector":
        weight = 1.0
    elif result_type == "graph":
        weight = 0.9
    elif result_type == "filter":
        weight = 0.8
    elif result_type == "hybrid":
        weight = 1.1
    else:
        weight = 1.0

    return base_score * weight


def attach_scores(results: list) -> list:
    """
    Ensure each result has a computed 'final_score'.
    """
    for r in results:
        r["final_score"] = score_result(r)
    return results