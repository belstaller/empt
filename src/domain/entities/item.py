"""Item entity.

An entity has identity (id) and a lifecycle. It protects its own invariants
inside the constructor and mutation methods — nothing outside should be able
to put an Item into an invalid state.
"""

from __future__ import annotations

import uuid
from datetime import datetime, timezone

from src.domain.value_objects.item_name import ItemName


class Item:
    """Represents an item in the system.

    Identity: ``id`` (UUID string, immutable after construction).
    """

    def __init__(
        self,
        *,
        id: str,
        name: ItemName,
        description: str,
        created_at: datetime,
        updated_at: datetime,
    ) -> None:
        if not id:
            raise ValueError("Item id must not be empty.")
        if not isinstance(name, ItemName):
            raise TypeError("name must be an ItemName value object.")

        self._id = id
        self._name = name
        self._description = description.strip()
        self._created_at = created_at
        self._updated_at = updated_at

    # ── factory ──────────────────────────────────────────────────────────────

    @classmethod
    def create(cls, *, name: str, description: str = "") -> "Item":
        """Create a brand-new Item with a generated id and timestamps."""
        now = datetime.now(tz=timezone.utc)
        return cls(
            id=str(uuid.uuid4()),
            name=ItemName(name),
            description=description,
            created_at=now,
            updated_at=now,
        )

    # ── properties ───────────────────────────────────────────────────────────

    @property
    def id(self) -> str:
        return self._id

    @property
    def name(self) -> ItemName:
        return self._name

    @property
    def description(self) -> str:
        return self._description

    @property
    def created_at(self) -> datetime:
        return self._created_at

    @property
    def updated_at(self) -> datetime:
        return self._updated_at

    # ── mutation ─────────────────────────────────────────────────────────────

    def update(self, *, name: str | None = None, description: str | None = None) -> None:
        """Update mutable fields and refresh the updated_at timestamp."""
        if name is not None:
            self._name = ItemName(name)  # validation happens inside ItemName
        if description is not None:
            self._description = description.strip()
        self._updated_at = datetime.now(tz=timezone.utc)

    # ── equality & representation ─────────────────────────────────────────────

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Item):
            return NotImplemented
        return self._id == other._id

    def __hash__(self) -> int:
        return hash(self._id)

    def __repr__(self) -> str:
        return f"Item(id={self._id!r}, name={self._name!r})"
