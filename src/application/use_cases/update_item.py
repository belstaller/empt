"""UpdateItemUseCase — updates an existing Item's mutable fields."""

from __future__ import annotations

from src.application.dtos.item_dtos import ItemOutputDTO, UpdateItemInputDTO
from src.application.mappers.item_mapper import ItemMapper
from src.domain.exceptions.domain_exceptions import ItemNotFoundError
from src.domain.repositories.item_repository import ItemRepository


class UpdateItemUseCase:
    """Updates name and/or description of an existing Item."""

    def __init__(self, item_repository: ItemRepository) -> None:
        self._repository = item_repository

    async def execute(self, dto: UpdateItemInputDTO) -> ItemOutputDTO:
        item = await self._repository.get_by_id(dto.item_id)
        if item is None:
            raise ItemNotFoundError(dto.item_id)

        # Mutation is delegated to the entity itself — invariants stay in domain
        item.update(name=dto.name, description=dto.description)
        await self._repository.save(item)

        return ItemMapper.to_output_dto(item)
