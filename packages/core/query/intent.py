# packages/core/query/intent.py

from typing import Dict

from packages.core.classifier.query_classifier import query_classifier


class QueryIntentDetector:
    """
    Determines intent and complexity of query.
    """

    def detect(self, parsed_query: Dict) -> Dict[str, str]:
        """
        Returns intent classification.
        """
        query = parsed_query.get("original", "")

        classification = query_classifier.classify(query)

        return {
            "type": classification.get("type", "simple"),
            "complexity": classification.get("complexity", "low"),
        }


intent_detector = QueryIntentDetector()