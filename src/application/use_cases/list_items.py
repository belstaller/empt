"""ListItemsUseCase — returns all Items."""

from __future__ import annotations

from dataclasses import dataclass

from src.application.dtos.item_dtos import ListItemsOutputDTO
from src.application.mappers.item_mapper import ItemMapper
from src.domain.repositories.item_repository import ItemRepository


@dataclass(frozen=True)
class ListItemsInputDTO:
    pass  # No filters yet — extend as needed (pagination, search, etc.)


class ListItemsUseCase:
    """Returns all persisted Items."""

    def __init__(self, item_repository: ItemRepository) -> None:
        self._repository = item_repository

    async def execute(self, dto: ListItemsInputDTO) -> ListItemsOutputDTO:
        items = await self._repository.list_all()
        output_dtos = [ItemMapper.to_output_dto(item) for item in items]
        return ListItemsOutputDTO(items=output_dtos, total=len(output_dtos))
