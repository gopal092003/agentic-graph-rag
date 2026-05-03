# apps/ingestion-service/src/extractor.py

from typing import Dict, Any

from packages.ontology.generator import ontology_generator
from packages.ontology.validator import ontology_validator


class Extractor:
    """
    Extract structured ontology from text chunk.
    """

    def extract(self, text: str) -> Dict[str, Any]:
        if not text:
            return {"entities": [], "relationships": []}

        ontology = ontology_generator.generate(text)
        ontology_validator.validate(ontology)

        return ontology


# Singleton
extractor = Extractor()