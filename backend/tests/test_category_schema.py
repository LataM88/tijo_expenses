"""Unit tests for category request schemas."""

import pytest
from pydantic import ValidationError

from app.schemas.category_schema import CategoryCreate


def test_category_create_accepts_valid_name_and_hex_color():
    # Arrange
    raw_data = {"name": "Food", "color": "#FF0000"}

    # Act
    category = CategoryCreate(**raw_data)

    # Assert
    assert category.name == "Food"
    assert category.color == "#FF0000"


def test_category_create_rejects_invalid_hex_color():
    # Arrange
    raw_data = {"name": "Food", "color": "red"}

    # Act & Assert
    with pytest.raises(ValidationError):
        CategoryCreate(**raw_data)


def test_category_create_rejects_empty_name():
    # Arrange
    raw_data = {"name": "", "color": "#4F46E5"}

    # Act & Assert
    with pytest.raises(ValidationError):
        CategoryCreate(**raw_data)
