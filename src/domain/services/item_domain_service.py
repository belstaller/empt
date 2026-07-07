"""ItemDomainService — domain logic that spans multiple entities or
doesn't naturally belong to a single entity.

Domain services receive their dependencies via constructor and
contain ONLY business rules — no I/O, no frameworks.
"""

from __future__ import annotations

from src.domain.entities.item import Item


class ItemDomainService:
    """Business rules that operate on Item objects."""

    def is_duplicate(self, candidate_name: str, existing_items: list[Item]) -> bool:
        """Return True if another item already has the same name (case-insensitive)."""
        normalised = candidate_name.strip().lower()
        return any(item.name.value.lower() == normalised for item in existing_items)

    def can_be_deleted(self, item: Item) -> bool:
        """Return True if the item is eligible for deletion.

        Extend this method with real business rules as the domain grows
        (e.g., locked items, referenced items, etc.).
        """
        _ = item  # placeholder — all items deletable for now
        return True
