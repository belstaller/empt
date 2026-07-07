"""Pydantic request/response schemas for the Item HTTP API.

These are HTTP-layer contracts only. They are NOT domain entities or
application DTOs — they exist solely for (de)serialisation and
OpenAPI documentation.
"""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


# ── Request schemas ───────────────────────────────────────────────────────────

class CreateItemRequest(BaseModel):
    """Payload for POST /api/v1/items."""

    name: str = Field(..., min_length=1, max_length=120, description="Item name")
    description: str = Field(default="", max_length=1000, description="Optional description")

    model_config = {"json_schema_extra": {"example": {"name": "My Item", "description": "A short description"}}}


class UpdateItemRequest(BaseModel):
    """Payload for PATCH /api/v1/items/{item_id}."""

    name: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=1000)


# ── Response schemas ──────────────────────────────────────────────────────────

class ItemResponse(BaseModel):
    """Single-item API response."""

    id: str
    name: str
    description: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class ItemListResponse(BaseModel):
    """Paginated / list API response."""

    items: list[ItemResponse]
    total: int
