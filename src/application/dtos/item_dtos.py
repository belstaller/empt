"""Item DTOs (Data Transfer Objects).

DTOs are plain data containers — they carry information across layer
boundaries without exposing domain internals. Using dataclasses keeps
them framework-agnostic (no Pydantic here; that lives in interfaces/).
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class CreateItemInputDTO:
    """Input contract for the CreateItemUseCase."""

    name: str
    description: str = ""


@dataclass(frozen=True)
class UpdateItemInputDTO:
    """Input contract for the UpdateItemUseCase."""

    item_id: str
    name: str | None = None
    description: str | None = None


@dataclass(frozen=True)
class ItemOutputDTO:
    """Output contract — safe to serialise and return to callers."""

    id: str
    name: str
    description: str
    created_at: datetime
    updated_at: datetime


@dataclass(frozen=True)
class ListItemsOutputDTO:
    """Output contract for list operations."""

    items: list[ItemOutputDTO]
    total: int
