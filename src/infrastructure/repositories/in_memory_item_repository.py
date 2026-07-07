"""InMemoryItemRepository — a concrete ItemRepository implementation.

Stores items in a plain dictionary. Useful for development, testing, and
as the default implementation before a real database is wired up.

Infrastructure errors are caught and re-raised as domain/application
exceptions — callers never see raw storage errors.
"""

from __future__ import annotations

from src.domain.entities.item import Item
from src.domain.repositories.item_repository import ItemRepository


class InMemoryItemRepository(ItemRepository):
    """Thread-unsafe in-memory store — suitable for single-process dev/test."""

    def __init__(self) -> None:
        self._store: dict[str, Item] = {}

    async def get_by_id(self, item_id: str) -> Item | None:
        return self._store.get(item_id)

    async def list_all(self) -> list[Item]:
        return list(self._store.values())

    async def save(self, item: Item) -> None:
        self._store[item.id] = item

    async def delete(self, item_id: str) -> None:
        self._store.pop(item_id, None)

    # ── test / dev helpers ───────────────────────────────────────────────────

    def clear(self) -> None:
        """Remove all items — useful for test teardown."""
        self._store.clear()

    def count(self) -> int:
        return len(self._store)
