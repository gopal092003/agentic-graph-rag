# apps/api-service/app/schemas/query.py

from typing import List, Dict, Any
from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    """
    Input query schema.
    """
    query: str = Field(..., min_length=1)
    top_k: int = Field(default=10, ge=1, le=50)


class ResultItem(BaseModel):
    """
    Individual result item.
    """
    type: str
    score: float = 0.0
    final_score: float = 0.0
    node: Dict[str, Any] | None = None
    relationship: Dict[str, Any] | None = None


class Reflection(BaseModel):
    """
    Reflection output schema.
    """
    confidence: float
    needs_refinement: bool


class QueryResponse(BaseModel):
    """
    Query response schema.
    """
    query: str
    results: List[ResultItem]
    reflection: Reflection