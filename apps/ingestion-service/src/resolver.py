# apps/ingestion-service/src/resolver.py

from typing import Dict, Any, List


class EntityResolver:
    """
    Resolves entity references across chunks.
    """

    def resolve(self, ontologies: List[Dict[str, Any]]) -> Dict[str, Any]:
        entity_map = {}
        relationships = []

        for ontology in ontologies:
            for e in ontology.get("entities", []):
                name = e.get("name")
                if not name:
                    continue

                key = name.lower()
                entity_map[key] = e

            relationships.extend(ontology.get("relationships", []))

        return {
            "entities": list(entity_map.values()),
            "relationships": relationships,
        }


# Singleton
resolver = EntityResolver()