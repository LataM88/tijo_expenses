"""Integration tests for the category endpoints."""

from fastapi import status
from fastapi.testclient import TestClient

from tests.integration.api_helpers import create_category, create_expense


def test_create_category_makes_it_available_in_category_list(client: TestClient):
    # Arrange
    create_category(client, name="Transport", color="#10B981")

    # Act
    response = client.get("/categories/")

    # Assert
    assert response.status_code == status.HTTP_200_OK
    categories = response.json()
    assert len(categories) == 1
    assert categories[0]["name"] == "Transport"
    assert categories[0]["color"] == "#10B981"


def test_create_category_returns_conflict_for_duplicate_name(client: TestClient):
    # Arrange
    create_category(client, name="Food")

    # Act
    response = create_category(client, name="Food", color="#FF0000")

    # Assert
    assert response.status_code == status.HTTP_409_CONFLICT


def test_delete_category_returns_conflict_when_expenses_are_linked(client: TestClient):
    # Arrange
    category_id = create_category(client, name="Health").json()["id"]
    create_expense(client, category_id=category_id)

    # Act
    response = client.delete(f"/categories/{category_id}")

    # Assert
    assert response.status_code == status.HTTP_409_CONFLICT
    remaining_names = [category["name"] for category in client.get("/categories/").json()]
    assert "Health" in remaining_names
