"""Unit tests for the ItemName value object."""

from __future__ import annotations

import pytest

from src.domain.value_objects.item_name import ItemName


class TestItemName:
    def test_valid_name(self) -> None:
        name = ItemName("Valid Name")
        assert name.value == "Valid Name"

    def test_strips_whitespace(self) -> None:
        name = ItemName("  padded  ")
        assert name.value == "padded"

    def test_empty_string_raises(self) -> None:
        with pytest.raises(ValueError, match="must not be empty"):
            ItemName("")

    def test_whitespace_only_raises(self) -> None:
        with pytest.raises(ValueError, match="must not be empty"):
            ItemName("   ")

    def test_exceeds_max_length_raises(self) -> None:
        with pytest.raises(ValueError, match="must not exceed"):
            ItemName("x" * 121)

    def test_exactly_max_length_is_ok(self) -> None:
        name = ItemName("x" * 120)
        assert len(name.value) == 120

    def test_equality(self) -> None:
        assert ItemName("Hello") == ItemName("Hello")

    def test_inequality(self) -> None:
        assert ItemName("Hello") != ItemName("World")

    def test_hash_consistency(self) -> None:
        assert hash(ItemName("Hello")) == hash(ItemName("Hello"))

    def test_str_representation(self) -> None:
        assert str(ItemName("Test")) == "Test"
