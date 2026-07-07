"""Item route handlers.

Controllers are thin:
  1. Validate HTTP input (Pydantic schemas handle this automatically)
  2. Call the appropriate use case
  3. Serialise the output DTO into an HTTP response

No business logic lives here.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, status

from src.application.dtos.item_dtos import (
    CreateItemInputDTO,
    UpdateItemInputDTO,
)
from src.application.use_cases.create_item import CreateItemUseCase
from src.application.use_cases.delete_item import DeleteItemUseCase, DeleteItemInputDTO
from src.application.use_cases.get_item import GetItemUseCase, GetItemInputDTO
from src.application.use_cases.list_items import ListItemsInputDTO, ListItemsUseCase
from src.application.use_cases.update_item import UpdateItemUseCase
from src.interfaces.api.dependencies import (
    get_create_item_use_case,
    get_delete_item_use_case,
    get_get_item_use_case,
    get_list_items_use_case,
    get_update_item_use_case,
)
from src.interfaces.api.schemas.item_schemas import (
    CreateItemRequest,
    ItemListResponse,
    ItemResponse,
    UpdateItemRequest,
)

router = APIRouter(prefix="/items", tags=["Items"])


@router.get(
    "",
    response_model=ItemListResponse,
    summary="List all items",
)
async def list_items(
    use_case: ListItemsUseCase = Depends(get_list_items_use_case),
) -> ItemListResponse:
    result = await use_case.execute(ListItemsInputDTO())
    return ItemListResponse(
        items=[ItemResponse(**item.__dict__) for item in result.items],
        total=result.total,
    )


@router.post(
    "",
    response_model=ItemResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new item",
)
async def create_item(
    body: CreateItemRequest,
    use_case: CreateItemUseCase = Depends(get_create_item_use_case),
) -> ItemResponse:
    dto = CreateItemInputDTO(name=body.name, description=body.description)
    result = await use_case.execute(dto)
    return ItemResponse(**result.__dict__)


@router.get(
    "/{item_id}",
    response_model=ItemResponse,
    summary="Get an item by ID",
)
async def get_item(
    item_id: str,
    use_case: GetItemUseCase = Depends(get_get_item_use_case),
) -> ItemResponse:
    result = await use_case.execute(GetItemInputDTO(item_id=item_id))
    return ItemResponse(**result.__dict__)


@router.patch(
    "/{item_id}",
    response_model=ItemResponse,
    summary="Update an item",
)
async def update_item(
    item_id: str,
    body: UpdateItemRequest,
    use_case: UpdateItemUseCase = Depends(get_update_item_use_case),
) -> ItemResponse:
    dto = UpdateItemInputDTO(
        item_id=item_id,
        name=body.name,
        description=body.description,
    )
    result = await use_case.execute(dto)
    return ItemResponse(**result.__dict__)


@router.delete(
    "/{item_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete an item",
)
async def delete_item(
    item_id: str,
    use_case: DeleteItemUseCase = Depends(get_delete_item_use_case),
) -> None:
    await use_case.execute(DeleteItemInputDTO(item_id=item_id))
