# packages/core/ranking/fusion.py

from typing import List, Dict, Any
from collections import defaultdict


class Fusion:
    """
    Combines results from multiple retrieval sources using
    Reciprocal Rank Fusion (RRF).
    """

    def reciprocal_rank_fusion(
        self,
        ranked_lists: List[List[Dict[str, Any]]],
        k: int = 60,
    ) -> List[Dict[str, Any]]:
        """
        Apply RRF to multiple ranked lists.

        Args:
            ranked_lists: list of ranked result lists
            k: constant (typically 60)

        Returns:
            fused ranked list
        """
        scores = defaultdict(float)
        item_map = {}

        for ranked in ranked_lists:
            for rank, item in enumerate(ranked):
                node = item.get("node")
                node_id = None

                if isinstance(node, dict):
                    node_id = node.get("id")

                if not node_id:
                    continue

                scores[node_id] += 1.0 / (k + rank)

                if node_id not in item_map:
                    item_map[node_id] = item

        # Sort by fused score
        sorted_items = sorted(
            scores.items(),
            key=lambda x: x[1],
            reverse=True,
        )

        results = []
        for node_id, score in sorted_items:
            item = item_map[node_id]
            item["fusion_score"] = score
            results.append(item)

        return results


fusion = Fusion()