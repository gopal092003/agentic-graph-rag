# packages/ontology/validator.py

from typing import Dict, Any, List


class OntologyValidationError(Exception):
    pass


class OntologyValidator:
    """
    Validates ontology structure.
    """

    def validate(self, ontology: Dict[str, Any]) -> None:
        if not isinstance(ontology, dict):
            raise OntologyValidationError("Ontology must be a dict")

        entities = ontology.get("entities", [])
        relationships = ontology.get("relationships", [])

        if not isinstance(entities, list):
            raise OntologyValidationError("entities must be a list")

        if not isinstance(relationships, list):
            raise OntologyValidationError("relationships must be a list")

        for e in entities:
            if not isinstance(e, dict) or "name" not in e:
                raise OntologyValidationError("Invalid entity format")

        for r in relationships:
            if not isinstance(r, dict):
                raise OntologyValidationError("Invalid relationship format")

            required = {"type", "source", "target"}
            if not required.issubset(r.keys()):
                raise OntologyValidationError(
                    f"Relationship missing required fields: {required}"
                )


# Singleton
ontology_validator = OntologyValidator()