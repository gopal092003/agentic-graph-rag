# packages/ontology/updater.py

from typing import Dict, Any

from packages.ontology.validator import ontology_validator


class OntologyUpdater:
    """
    Updates existing ontology with new elements.
    """

    def update(
        self,
        base: Dict[str, Any],
        new: Dict[str, Any],
    ) -> Dict[str, Any]:
        ontology_validator.validate(base)
        ontology_validator.validate(new)

        entities = {e["name"]: e for e in base.get("entities", [])}
        for e in new.get("entities", []):
            entities[e["name"]] = e

        relationships = base.get("relationships", []) + new.get(
            "relationships", []
        )

        return {
            "entities": list(entities.values()),
            "relationships": relationships,
        }


# Singleton
ontology_updater = OntologyUpdater()