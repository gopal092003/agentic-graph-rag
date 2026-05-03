# packages/llm/validator.py

from typing import Any, Dict, List, Optional


class LLMValidationError(Exception):
    """Raised when LLM output fails validation."""
    pass


# --- Generic Validators ---

def validate_not_empty(text: Optional[str]) -> None:
    if not text or not text.strip():
        raise LLMValidationError("LLM response is empty")


def validate_type(value: Any, expected_type: Any, field: str) -> None:
    if not isinstance(value, expected_type):
        raise LLMValidationError(
            f"Invalid type for '{field}'. Expected {expected_type}, got {type(value)}"
        )


def validate_required_fields(data: Dict[str, Any], required_fields: List[str]) -> None:
    missing = [f for f in required_fields if f not in data]
    if missing:
        raise LLMValidationError(f"Missing required fields: {missing}")


# --- Planner Output Validation ---

def validate_plan(plan: Dict[str, Any]) -> None:
    """
    Expected structure:
    {
        "steps": [
            {
                "tool": "vector|graph|filter",
                "input": {...}
            }
        ]
    }
    """
    validate_required_fields(plan, ["steps"])
    validate_type(plan["steps"], list, "steps")

    for i, step in enumerate(plan["steps"]):
        if not isinstance(step, dict):
            raise LLMValidationError(f"Step {i} must be a dict")

        validate_required_fields(step, ["tool", "input"])

        if step["tool"] not in {"vector", "graph", "filter", "hybrid"}:
            raise LLMValidationError(f"Invalid tool in step {i}: {step['tool']}")

        if not isinstance(step["input"], dict):
            raise LLMValidationError(f"Step {i} input must be a dict")


# --- Cypher Validation ---

FORBIDDEN_KEYWORDS = {
    "DELETE",
    "DETACH DELETE",
    "DROP",
    "REMOVE",
    "SET",  # optional: restrict mutation
}


def validate_cypher(query: str) -> None:
    """
    Basic safety validation for generated Cypher queries.
    Prevents destructive operations.
    """
    validate_not_empty(query)

    upper_query = query.upper()

    for keyword in FORBIDDEN_KEYWORDS:
        if keyword in upper_query:
            raise LLMValidationError(f"Forbidden keyword in Cypher query: {keyword}")

    if "MATCH" not in upper_query:
        raise LLMValidationError("Cypher query must contain MATCH clause")


# --- Ontology Validation ---

def validate_ontology(ontology: Dict[str, Any]) -> None:
    """
    Expected structure:
    {
        "entities": [...],
        "relationships": [...]
    }
    """
    validate_required_fields(ontology, ["entities", "relationships"])

    validate_type(ontology["entities"], list, "entities")
    validate_type(ontology["relationships"], list, "relationships")

    for entity in ontology["entities"]:
        if not isinstance(entity, dict):
            raise LLMValidationError("Each entity must be a dict")

        validate_required_fields(entity, ["name"])

    for rel in ontology["relationships"]:
        if not isinstance(rel, dict):
            raise LLMValidationError("Each relationship must be a dict")

        validate_required_fields(rel, ["type", "source", "target"])


# --- Generic Structured Output Validation ---

def validate_schema(
    data: Dict[str, Any],
    schema: Dict[str, type],
) -> None:
    """
    Validate dict against simple schema:
    schema = {"field": type}
    """
    for field, field_type in schema.items():
        if field not in data:
            raise LLMValidationError(f"Missing field: {field}")

        if not isinstance(data[field], field_type):
            raise LLMValidationError(
                f"Invalid type for '{field}', expected {field_type}"
            )