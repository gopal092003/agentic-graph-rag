# packages/ontology/evolution.py

from typing import Dict, Any


class OntologyEvolution:
    """
    Handles ontology evolution decisions.
    """

    def detect_changes(
        self,
        old: Dict[str, Any],
        new: Dict[str, Any],
    ) -> Dict[str, Any]:
        old_entities = {e["name"] for e in old.get("entities", [])}
        new_entities = {e["name"] for e in new.get("entities", [])}

        added = new_entities - old_entities
        removed = old_entities - new_entities

        return {
            "added_entities": list(added),
            "removed_entities": list(removed),
        }

    def needs_migration(self, changes: Dict[str, Any]) -> bool:
        return bool(
            changes.get("added_entities") or changes.get("removed_entities")
        )


# Singleton
ontology_evolution = OntologyEvolution()