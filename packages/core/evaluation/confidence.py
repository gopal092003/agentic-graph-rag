# packages/core/evaluation/confidence.py

from typing import List, Dict, Any


class ConfidenceScorer:
    """
    Computes confidence score for final answers based on retrieval signals.
    """

    def score(self, results: List[Dict[str, Any]]) -> float:
        """
        Compute confidence score in range [0, 1].
        Based on:
        - average score
        - number of results
        - score variance (optional heuristic)
        """
        if not results:
            return 0.0

        scores = [r.get("final_score", r.get("score", 0.0)) for r in results]

        avg_score = sum(scores) / len(scores)

        # Heuristic: more results with high scores increases confidence
        count_factor = min(len(results) / 10.0, 1.0)

        confidence = avg_score * 0.7 + count_factor * 0.3

        # Clamp
        return max(0.0, min(1.0, confidence))


# Singleton
confidence_scorer = ConfidenceScorer()