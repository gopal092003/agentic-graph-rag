# packages/core/ranking/reranker.py

from typing import List, Dict, Any

from packages.core.ranking.scoring import attach_scores


class Reranker:
    """
    Re-ranks retrieval results based on computed scores.
    """

    def rerank(
        self,
        results: List[Dict[str, Any]],
        top_k: int = 10,
    ) -> List[Dict[str, Any]]:
        if not results:
            return []

        # Attach scores
        scored = attach_scores(results)

        # Sort by final score descending
        scored.sort(key=lambda x: x.get("final_score", 0.0), reverse=True)

        return scored[:top_k]


reranker = Reranker()