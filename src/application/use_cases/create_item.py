"""CreateItemUseCase — creates a new Item after checking for duplicates.

Each use case is a single class with one public method: execute(dto).
Dependencies are injected via __init__ so they can be swapped in tests.
"""

from __future__ import annotations

from src.application.dtos.item_dtos import CreateItemInputDTO, ItemOutputDTO
from src.application.mappers.item_mapper import ItemMapper
from src.domain.entities.item import Item
from src.domain.exceptions.domain_exceptions import ItemAlreadyExistsError
from src.domain.repositories.item_repository import ItemRepository
from src.domain.services.item_domain_service import ItemDomainService


class CreateItemUseCase:
    """Creates a new Item and persists it."""

    def __init__(
        self,
        item_repository: ItemRepository,
        item_domain_service: ItemDomainService,
    ) -> None:
        self._repository = item_repository
        self._domain_service = item_domain_service

    async def execute(self, dto: CreateItemInputDTO) -> ItemOutputDTO:
        existing = await self._repository.list_all()

        if self._domain_service.is_duplicate(dto.name, existing):
            raise ItemAlreadyExistsError(dto.name)

        item = Item.create(name=dto.name, description=dto.description)
        await self._repository.save(item)

        return ItemMapper.to_output_dto(item)
