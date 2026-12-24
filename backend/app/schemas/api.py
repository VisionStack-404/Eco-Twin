"""Common API response, pagination, and frontend-ready GeoJSON schemas."""

from typing import Generic, List, Optional, TypeVar
from pydantic import BaseModel, Field

T = TypeVar("T")


class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    total: int = Field(..., ge=0)
    limit: int = Field(..., ge=1, le=500)
    offset: int = Field(..., ge=0)


class HealthResponse(BaseModel):
    status: str = "ok"
    service: str = "EcoTwin"
    version: str = "1.0.0"


class IngestionResultResponse(BaseModel):
    accepted: int
    rejected: int
    dedup_hashes: List[str] = Field(default_factory=list)
    quality_scores: List[float] = Field(default_factory=list)
    errors: List[str] = Field(default_factory=list)


class ErrorResponse(BaseModel):
    detail: str
    code: Optional[str] = None
