"""DeleteItemUseCase — removes an Item from the repository."""

from __future__ import annotations

from dataclasses import dataclass

from src.domain.exceptions.domain_exceptions import ItemNotFoundError
from src.domain.repositories.item_repository import ItemRepository
from src.domain.services.item_domain_service import ItemDomainService


@dataclass(frozen=True)
class DeleteItemInputDTO:
    item_id: str


class DeleteItemUseCase:
    """Deletes an Item if it exists and the domain rules allow it."""

    def __init__(
        self,
        item_repository: ItemRepository,
        item_domain_service: ItemDomainService,
    ) -> None:
        self._repository = item_repository
        self._domain_service = item_domain_service

    async def execute(self, dto: DeleteItemInputDTO) -> None:
        item = await self._repository.get_by_id(dto.item_id)
        if item is None:
            raise ItemNotFoundError(dto.item_id)

        # Domain service enforces deletion eligibility rules
        if not self._domain_service.can_be_deleted(item):
            raise ValueError(f"Item '{item.id}' cannot be deleted.")

        await self._repository.delete(dto.item_id)
