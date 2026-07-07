"""Custom domain exceptions.

Using typed exceptions lets the interfaces layer map them to the
correct HTTP status codes without any business logic leaking outward.
"""

from __future__ import annotations


class DomainException(Exception):
    """Base class for all domain exceptions."""


class ItemNotFoundError(DomainException):
    """Raised when an Item cannot be located by its id."""

    def __init__(self, item_id: str) -> None:
        super().__init__(f"Item with id '{item_id}' was not found.")
        self.item_id = item_id


class ItemAlreadyExistsError(DomainException):
    """Raised when an Item with the same name already exists."""

    def __init__(self, name: str) -> None:
        super().__init__(f"An item named '{name}' already exists.")
        self.name = name


class ItemValidationError(DomainException):
    """Raised when an Item fails business-rule validation."""
