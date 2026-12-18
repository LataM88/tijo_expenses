"""Integration tests for user registration, login and the protected profile endpoint."""

from fastapi import status
from fastapi.testclient import TestClient

from tests.integration.api_helpers import build_auth_headers, login_user, register_user


def test_register_user_returns_created_user_with_normalized_email(client: TestClient):
    # Arrange
    mixed_case_email = "Latmic@Example.COM"

    # Act
    response = register_user(client, email=mixed_case_email)

    # Assert
    assert response.status_code == status.HTTP_201_CREATED
    body = response.json()
    assert body["email"] == "latmic@example.com"
    assert body["first_name"] == "Michal"
    assert "password" not in body


def test_register_user_returns_conflict_for_duplicate_email(client: TestClient):
    # Arrange
    register_user(client, email="latmic@example.com")

    # Act
    response = register_user(client, email="LATMIC@example.com")

    # Assert
    assert response.status_code == status.HTTP_409_CONFLICT


def test_login_user_returns_bearer_token_for_valid_credentials(client: TestClient):
    # Arrange
    register_user(client)

    # Act
    response = login_user(client)

    # Assert
    assert response.status_code == status.HTTP_200_OK
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["access_token"]


def test_get_current_user_returns_profile_for_valid_token(client: TestClient):
    # Arrange
    register_user(client, email="alice@example.com", first_name="Alice")
    access_token = login_user(client, email="alice@example.com").json()["access_token"]

    # Act
    response = client.get("/users/me", headers=build_auth_headers(access_token))

    # Assert
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["email"] == "alice@example.com"
    assert response.json()["first_name"] == "Alice"
