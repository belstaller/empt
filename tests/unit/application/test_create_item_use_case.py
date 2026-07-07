"""Unit tests for CreateItemUseCase."""

from __future__ import annotations

import pytest

from src.application.dtos.item_dtos import CreateItemInputDTO
from src.application.use_cases.create_item import CreateItemUseCase
from src.domain.exceptions.domain_exceptions import ItemAlreadyExistsError
from src.domain.services.item_domain_service import ItemDomainService
from src.infrastructure.repositories.in_memory_item_repository import (
    InMemoryItemRepository,
)


@pytest.fixture
def repository() -> InMemoryItemRepository:
    return InMemoryItemRepository()


@pytest.fixture
def domain_service() -> ItemDomainService:
    return ItemDomainService()


@pytest.fixture
def use_case(
    repository: InMemoryItemRepository,
    domain_service: ItemDomainService,
) -> CreateItemUseCase:
    return CreateItemUseCase(
        item_repository=repository,
        item_domain_service=domain_service,
    )


class TestCreateItemUseCase:
    async def test_creates_item_successfully(
        self, use_case: CreateItemUseCase, repository: InMemoryItemRepository
    ) -> None:
        dto = CreateItemInputDTO(name="My Item", description="A description")
        result = await use_case.execute(dto)

        assert result.name == "My Item"
        assert result.description == "A description"
        assert result.id
        assert repository.count() == 1

    async def test_returns_output_dto_not_entity(
        self, use_case: CreateItemUseCase
    ) -> None:
        from src.application.dtos.item_dtos import ItemOutputDTO

        dto = CreateItemInputDTO(name="Item")
        result = await use_case.execute(dto)
        assert isinstance(result, ItemOutputDTO)

    async def test_duplicate_name_raises_error(
        self, use_case: CreateItemUseCase
    ) -> None:
        dto = CreateItemInputDTO(name="Duplicate")
        await use_case.execute(dto)

        with pytest.raises(ItemAlreadyExistsError):
            await use_case.execute(dto)

    async def test_duplicate_check_is_case_insensitive(
        self, use_case: CreateItemUseCase
    ) -> None:
        await use_case.execute(CreateItemInputDTO(name="item"))
        with pytest.raises(ItemAlreadyExistsError):
            await use_case.execute(CreateItemInputDTO(name="ITEM"))

    async def test_empty_name_raises_error(
        self, use_case: CreateItemUseCase
    ) -> None:
        with pytest.raises(ValueError):
            await use_case.execute(CreateItemInputDTO(name=""))
