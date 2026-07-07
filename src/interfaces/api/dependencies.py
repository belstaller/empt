"""Dependency injection wiring for FastAPI.

This module constructs the dependency graph:
  infrastructure (repositories) → application (use cases) → interfaces (routes)

FastAPI's Depends() system calls these functions on each request,
injecting the correct concrete implementations.
"""

from __future__ import annotations

from functools import lru_cache

from fastapi import Depends

from src.application.use_cases.create_item import CreateItemUseCase
from src.application.use_cases.delete_item import DeleteItemUseCase
from src.application.use_cases.get_item import GetItemUseCase
from src.application.use_cases.list_items import ListItemsUseCase
from src.application.use_cases.update_item import UpdateItemUseCase
from src.domain.repositories.item_repository import ItemRepository
from src.domain.services.item_domain_service import ItemDomainService
from src.infrastructure.repositories.in_memory_item_repository import (
    InMemoryItemRepository,
)


# ── Singletons ────────────────────────────────────────────────────────────────

@lru_cache
def _get_item_repository() -> InMemoryItemRepository:
    """Singleton in-memory repository.  Swap for a real DB implementation here."""
    return InMemoryItemRepository()


@lru_cache
def _get_item_domain_service() -> ItemDomainService:
    return ItemDomainService()


# ── Use-case factories (one per request via FastAPI Depends) ──────────────────

def get_create_item_use_case(
    repo: ItemRepository = Depends(_get_item_repository),
    svc: ItemDomainService = Depends(_get_item_domain_service),
) -> CreateItemUseCase:
    return CreateItemUseCase(item_repository=repo, item_domain_service=svc)


def get_get_item_use_case(
    repo: ItemRepository = Depends(_get_item_repository),
) -> GetItemUseCase:
    return GetItemUseCase(item_repository=repo)


def get_list_items_use_case(
    repo: ItemRepository = Depends(_get_item_repository),
) -> ListItemsUseCase:
    return ListItemsUseCase(item_repository=repo)


def get_update_item_use_case(
    repo: ItemRepository = Depends(_get_item_repository),
) -> UpdateItemUseCase:
    return UpdateItemUseCase(item_repository=repo)


def get_delete_item_use_case(
    repo: ItemRepository = Depends(_get_item_repository),
    svc: ItemDomainService = Depends(_get_item_domain_service),
) -> DeleteItemUseCase:
    return DeleteItemUseCase(item_repository=repo, item_domain_service=svc)
