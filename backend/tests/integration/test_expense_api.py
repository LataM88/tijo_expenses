"""Integration tests for the expense endpoints."""

from datetime import date, timedelta
from decimal import Decimal

from fastapi import status
from fastapi.testclient import TestClient

from tests.integration.api_helpers import create_category, create_expense


def test_create_expense_returns_expense_with_nested_category(client: TestClient):
    # Arrange
    category_id = create_category(client, name="Fuel", color="#F59E0B").json()["id"]

    # Act
    response = create_expense(
        client, category_id=category_id, amount="120.50", description="Gas station"
    )

    # Assert
    assert response.status_code == status.HTTP_201_CREATED
    body = response.json()
    assert Decimal(str(body["amount"])) == Decimal("120.50")
    assert body["description"] == "Gas station"
    assert body["category"]["name"] == "Fuel"


def test_create_expense_returns_bad_request_for_future_date(client: TestClient):
    # Arrange
    category_id = create_category(client).json()["id"]
    tomorrow = date.today() + timedelta(days=1)

    # Act
    response = create_expense(client, category_id=category_id, expense_date=tomorrow)

    # Assert
    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert client.get("/expenses/").json() == []


def test_delete_expense_removes_it_from_expense_list(client: TestClient):
    # Arrange
    category_id = create_category(client).json()["id"]
    expense_id = create_expense(client, category_id=category_id).json()["id"]

    # Act
    response = client.delete(f"/expenses/{expense_id}")

    # Assert
    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert client.get("/expenses/").json() == []
