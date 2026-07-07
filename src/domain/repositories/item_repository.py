"""Abstract repository interface for Item persistence.

This file defines WHAT operations are available.
HOW they are implemented lives exclusively in infrastructure/.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.domain.entities.item import Item


class ItemRepository(ABC):
    """Contract for Item persistence operations."""

    @abstractmethod
    async def get_by_id(self, item_id: str) -> Item | None:
        """Return the Item with the given id, or None if not found."""
        ...

    @abstractmethod
    async def list_all(self) -> list[Item]:
        """Return all stored Items."""
        ...

    @abstractmethod
    async def save(self, item: Item) -> None:
        """Persist a new or updated Item."""
        ...

    @abstractmethod
    async def delete(self, item_id: str) -> None:
        """Remove the Item with the given id (no-op if not found)."""
        ...
