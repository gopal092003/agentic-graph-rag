# packages/core/evaluation/feedback.py

from typing import Dict, Any, List

from packages.observability.logger import get_logger

_logger = get_logger("evaluation.feedback")


class FeedbackManager:
    """
    Collects and processes user/system feedback.
    """

    def __init__(self) -> None:
        self._store: List[Dict[str, Any]] = []

    def record(
        self,
        query: str,
        results: List[Dict[str, Any]],
        feedback: Dict[str, Any],
    ) -> None:
        """
        Store feedback entry.
        """
        entry = {
            "query": query,
            "results": results,
            "feedback": feedback,
        }

        self._store.append(entry)
        _logger.info(f"Feedback recorded for query: {query}")

    def get_all(self) -> List[Dict[str, Any]]:
        return self._store

    def clear(self) -> None:
        self._store = []


# Singleton
feedback_manager = FeedbackManager()