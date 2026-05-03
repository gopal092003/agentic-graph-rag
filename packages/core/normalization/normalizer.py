# packages/core/normalization/normalizer.py

import re
from typing import Dict, List


class QueryNormalizer:
    """
    Normalizes user queries for consistent downstream processing.
    """

    def normalize_text(self, text: str) -> str:
        """
        Basic text normalization:
        - lowercase
        - trim spaces
        - remove extra whitespace
        """
        if not text:
            return ""

        text = text.lower().strip()
        text = re.sub(r"\s+", " ", text)
        return text

    def normalize_entities(self, entities: List[str]) -> List[str]:
        """
        Normalize extracted entities.
        """
        normalized = []
        for e in entities:
            if not e:
                continue
            val = self.normalize_text(e)
            if val and val not in normalized:
                normalized.append(val)
        return normalized

    def normalize_filters(self, filters: Dict) -> Dict:
        """
        Normalize filter keys/values.
        """
        normalized = {}

        for k, v in filters.items():
            key = self.normalize_text(str(k))

            if isinstance(v, str):
                value = self.normalize_text(v)
            else:
                value = v

            normalized[key] = value

        return normalized

    def normalize(self, parsed_query: Dict) -> Dict:
        """
        Normalize full parsed query structure.
        """
        return {
            "original": parsed_query.get("original", ""),
            "normalized_query": self.normalize_text(parsed_query.get("original", "")),
            "entities": self.normalize_entities(parsed_query.get("entities", [])),
            "keywords": self.normalize_entities(parsed_query.get("keywords", [])),
            "filters": self.normalize_filters(parsed_query.get("filters", {})),
        }


# Singleton
query_normalizer = QueryNormalizer()