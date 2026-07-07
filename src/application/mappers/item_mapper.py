"""ItemMapper — translates between domain entities and DTOs.

Mappers live in application/ because they know both the domain entity
shape and the DTO contract, but contain no business logic.
"""

from __future__ import annotations

from src.application.dtos.item_dtos import ItemOutputDTO
from src.domain.entities.item import Item


class ItemMapper:
    """Converts Item domain entities to ItemOutputDTOs."""

    @staticmethod
    def to_output_dto(item: Item) -> ItemOutputDTO:
        return ItemOutputDTO(
            id=item.id,
            name=item.name.value,
            description=item.description,
            created_at=item.created_at,
            updated_at=item.updated_at,
        )
