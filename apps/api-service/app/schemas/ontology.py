# apps/api-service/app/schemas/ontology.py

from typing import List, Dict, Any
from pydantic import BaseModel, Field


class Entity(BaseModel):
    name: str
    properties: List[str] = Field(default_factory=list)


class Relationship(BaseModel):
    type: str
    source: str
    target: str
    properties: List[str] = Field(default_factory=list)


class Ontology(BaseModel):
    entities: List[Entity]
    relationships: List[Relationship]


class OntologyRequest(BaseModel):
    """
    Input text for ontology generation.
    """
    text: str = Field(..., min_length=1)


class OntologyResponse(BaseModel):
    ontology: Ontology


class OntologyUpdateRequest(BaseModel):
    """
    Update existing ontology.
    """
    base: Ontology
    new: Ontology


class OntologyVersion(BaseModel):
    version: str
    timestamp: str
    metadata: Dict[str, Any] | None = None