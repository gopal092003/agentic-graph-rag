# packages/ontology/versioning.py

from typing import Dict, Any
from datetime import datetime

from packages.utils.helpers import hash_text


class OntologyVersionManager:
    """
    Handles ontology versioning.
    """

    def create_version(self, ontology: Dict[str, Any]) -> str:
        """
        Generate version hash based on ontology content.
        """
        raw = str(sorted(ontology.items()))
        return hash_text(raw)

    def build_metadata(self, ontology: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "version": self.create_version(ontology),
            "timestamp": datetime.utcnow().isoformat(),
        }

    def is_same_version(
        self,
        old_meta: Dict[str, Any],
        new_meta: Dict[str, Any],
    ) -> bool:
        return old_meta.get("version") == new_meta.get("version")


# Singleton
ontology_version_manager = OntologyVersionManager()