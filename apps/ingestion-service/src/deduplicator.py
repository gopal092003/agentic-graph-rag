# apps/ingestion-service/src/deduplicator.py

from typing import Dict, Any, List, Set, Tuple


class Deduplicator:
    """
    Removes duplicate entities and relationships.
    """

    def deduplicate(self, ontology: Dict[str, Any]) -> Dict[str, Any]:
        entities = ontology.get("entities", [])
        relationships = ontology.get("relationships", [])

        # Deduplicate entities by name
        seen_entities: Set[str] = set()
        unique_entities: List[Dict[str, Any]] = []

        for e in entities:
            name = e.get("name")
            if not name:
                continue

            key = name.lower()
            if key not in seen_entities:
                seen_entities.add(key)
                unique_entities.append(e)

        # Deduplicate relationships by tuple
        seen_rels: Set[Tuple[str, str, str]] = set()
        unique_rels: List[Dict[str, Any]] = []

        for r in relationships:
            key = (
                r.get("type"),
                r.get("source"),
                r.get("target"),
            )

            if key not in seen_rels:
                seen_rels.add(key)
                unique_rels.append(r)

        return {
            "entities": unique_entities,
            "relationships": unique_rels,
        }


# Singleton
deduplicator = Deduplicator()