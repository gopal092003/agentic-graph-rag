# apps/api-service/app/schemas/common.py

from typing import Optional, Any, Dict
from pydantic import BaseModel, Field


class BaseResponse(BaseModel):
    """
    Standard API response wrapper.
    """
    success: bool = True
    message: Optional[str] = None


class ErrorResponse(BaseModel):
    """
    Error response schema.
    """
    success: bool = False
    error: str


class HealthResponse(BaseModel):
    """
    Health check response.
    """
    status: str = Field(default="ok")
    service: str
    details: Optional[Dict[str, Any]] = None