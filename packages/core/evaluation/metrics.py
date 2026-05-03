# packages/core/evaluation/metrics.py

from typing import List, Dict, Any


class EvaluationMetrics:
    """
    Basic evaluation metrics for retrieval quality.
    """

    def precision_at_k(self, results: List[Dict[str, Any]], k: int) -> float:
        """
        Precision@K = relevant items in top K / K
        Assumes each result may have "relevant": bool
        """
        if not results or k <= 0:
            return 0.0

        top_k = results[:k]
        relevant = sum(1 for r in top_k if r.get("relevant", False))
        return relevant / float(k)

    def recall_at_k(self, results: List[Dict[str, Any]], total_relevant: int, k: int) -> float:
        """
        Recall@K = relevant items in top K / total relevant items
        """
        if not results or total_relevant <= 0:
            return 0.0

        top_k = results[:k]
        relevant = sum(1 for r in top_k if r.get("relevant", False))
        return relevant / float(total_relevant)

    def mrr(self, results: List[Dict[str, Any]]) -> float:
        """
        Mean Reciprocal Rank (single query version)
        """
        for idx, r in enumerate(results):
            if r.get("relevant", False):
                return 1.0 / (idx + 1)
        return 0.0

    def average_score(self, results: List[Dict[str, Any]]) -> float:
        """
        Average score of results (uses 'final_score' if available)
        """
        if not results:
            return 0.0

        scores = [r.get("final_score", r.get("score", 0.0)) for r in results]
        return sum(scores) / len(scores)


# Singleton
evaluation_metrics = EvaluationMetrics()