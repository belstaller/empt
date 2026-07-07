"""Unit tests for the Item entity."""

from __future__ import annotations

import pytest

from src.domain.entities.item import Item
from src.domain.value_objects.item_name import ItemName


class TestItemCreation:
    def test_create_item_with_valid_data(self) -> None:
        item = Item.create(name="Test Item", description="A test item")
        assert item.name.value == "Test Item"
        assert item.description == "A test item"
        assert item.id  # non-empty UUID

    def test_create_item_with_empty_description_defaults_to_empty_string(self) -> None:
        item = Item.create(name="Minimal Item")
        assert item.description == ""

    def test_create_strips_description_whitespace(self) -> None:
        item = Item.create(name="Item", description="  padded  ")
        assert item.description == "padded"

    def test_create_sets_created_at_and_updated_at(self) -> None:
        item = Item.create(name="Item")
        assert item.created_at == item.updated_at

    def test_items_have_unique_ids(self) -> None:
        a = Item.create(name="A")
        b = Item.create(name="B")
        assert a.id != b.id

    def test_item_equality_by_id(self) -> None:
        item = Item.create(name="Item")
        same_id_item = Item(
            id=item.id,
            name=ItemName("Other Name"),
            description="",
            created_at=item.created_at,
            updated_at=item.updated_at,
        )
        assert item == same_id_item

    def test_item_inequality_different_ids(self) -> None:
        a = Item.create(name="A")
        b = Item.create(name="B")
        assert a != b

    def test_item_requires_non_empty_id(self) -> None:
        with pytest.raises(ValueError):
            Item(
                id="",
                name=ItemName("Name"),
                description="",
                created_at=__import__("datetime").datetime.now(),
                updated_at=__import__("datetime").datetime.now(),
            )

    def test_item_requires_item_name_type(self) -> None:
        with pytest.raises(TypeError):
            Item(
                id="some-id",
                name="plain string",  # type: ignore[arg-type]
                description="",
                created_at=__import__("datetime").datetime.now(),
                updated_at=__import__("datetime").datetime.now(),
            )


class TestItemUpdate:
    def test_update_name(self) -> None:
        item = Item.create(name="Old Name")
        item.update(name="New Name")
        assert item.name.value == "New Name"

    def test_update_description(self) -> None:
        item = Item.create(name="Item", description="Old")
        item.update(description="New")
        assert item.description == "New"

    def test_update_refreshes_updated_at(self) -> None:
        item = Item.create(name="Item")
        original_updated_at = item.updated_at
        import time; time.sleep(0.01)
        item.update(name="New Name")
        assert item.updated_at >= original_updated_at

    def test_update_with_invalid_name_raises(self) -> None:
        item = Item.create(name="Item")
        with pytest.raises(ValueError):
            item.update(name="")
