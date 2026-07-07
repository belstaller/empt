"""GetItemUseCase — retrieves a single Item by id."""

from __future__ import annotations

from dataclasses import dataclass

from src.application.dtos.item_dtos import ItemOutputDTO
from src.application.mappers.item_mapper import ItemMapper
from src.domain.exceptions.domain_exceptions import ItemNotFoundError
from src.domain.repositories.item_repository import ItemRepository


@dataclass(frozen=True)
class GetItemInputDTO:
    item_id: str


class GetItemUseCase:
    """Fetches a single Item by its id."""

    def __init__(self, item_repository: ItemRepository) -> None:
        self._repository = item_repository

    async def execute(self, dto: GetItemInputDTO) -> ItemOutputDTO:
        item = await self._repository.get_by_id(dto.item_id)
        if item is None:
            raise ItemNotFoundError(dto.item_id)
        return ItemMapper.to_output_dto(item)
