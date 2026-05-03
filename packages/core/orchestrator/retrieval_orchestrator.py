# packages/core/orchestrator/retrieval_orchestrator.py

from typing import Dict, Any, List

from packages.core.query.parser import query_parser
from packages.core.query.intent import intent_detector
from packages.core.query.decomposer import query_decomposer

from packages.core.normalization.normalizer import query_normalizer

from packages.core.orchestrator.router import router
from packages.core.orchestrator.strategy import retrieval_strategy
from packages.core.orchestrator.execution_plan import ExecutionPlan

from packages.core.agents.planner import planner
from packages.core.agents.executor import executor
from packages.core.agents.reflector import reflector

from packages.core.ranking.reranker import reranker

from packages.observability.logger import get_logger

_logger = get_logger("orchestrator")


class RetrievalOrchestrator:
    """
    End-to-end orchestration of query → retrieval → ranking → reflection.
    """

    def run(self, query: str) -> Dict[str, Any]:
        # --- Parse ---
        parsed = query_parser.parse(query)

        # --- Normalize ---
        normalized = query_normalizer.normalize(parsed)

        # --- Intent ---
        intent = intent_detector.detect(normalized)

        # --- Decompose ---
        sub_queries = query_decomposer.decompose(normalized, intent)

        all_results: List[Dict[str, Any]] = []

        for sub in sub_queries:
            sub_query = sub.get("query", query)

            # --- Fast route ---
            routed = router.route(sub_query)

            # --- Strategy ---
            strategy = retrieval_strategy.select(intent)

            # --- Plan ---
            if strategy.get("mode") in {"vector", "filter"}:
                plan_obj = ExecutionPlan.from_router(routed, sub_query)
            else:
                plan = planner.plan(sub_query)
                plan_obj = ExecutionPlan.from_planner(plan)

            # --- Execute ---
            results = executor.execute(plan_obj.to_dict())

            all_results.extend(results)

        # --- Rank ---
        ranked = reranker.rerank(all_results)

        # --- Reflect ---
        reflection = reflector.reflect(ranked)

        return {
            "query": query,
            "results": ranked,
            "reflection": reflection,
        }


# Singleton
retrieval_orchestrator = RetrievalOrchestrator()