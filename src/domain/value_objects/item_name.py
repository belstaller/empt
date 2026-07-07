"""ItemName value object.

Value objects are immutable and compared by value, not identity.
All validation of the concept lives here — one place, enforced at construction.
"""

from __future__ import annotations


class ItemName:
    """Represents a validated item name.

    Rules:
    - Must be a non-empty string
    - Maximum 120 characters
    - Leading/trailing whitespace is stripped
    """

    MAX_LENGTH: int = 120

    def __init__(self, value: str) -> None:
        stripped = value.strip()
        if not stripped:
            raise ValueError("Item name must not be empty.")
        if len(stripped) > self.MAX_LENGTH:
            raise ValueError(
                f"Item name must not exceed {self.MAX_LENGTH} characters, "
                f"got {len(stripped)}."
            )
        self._value = stripped

    @property
    def value(self) -> str:
        return self._value

    # ── equality & hashing ───────────────────────────────────────────────────

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ItemName):
            return NotImplemented
        return self._value == other._value

    def __hash__(self) -> int:
        return hash(self._value)

    def __repr__(self) -> str:
        return f"ItemName({self._value!r})"

    def __str__(self) -> str:
        return self._value
