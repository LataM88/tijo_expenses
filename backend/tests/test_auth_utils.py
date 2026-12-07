"""Unit tests for password hashing and JWT authentication utilities."""

from datetime import timedelta

import pytest
from fastapi import HTTPException

from app.utils.jwt import create_access_token, verify_access_token
from app.utils.utils import hash_password, verify_password


def test_hash_password_returns_bcrypt_hash_different_from_plain_text():
    # Arrange
    plain_password = "StrongPassword123!"

    # Act
    hashed_password = hash_password(plain_password)

    # Assert
    assert hashed_password != plain_password
    assert hashed_password.startswith("$2")


def test_verify_password_returns_true_for_matching_password():
    # Arrange
    plain_password = "StrongPassword123!"
    hashed_password = hash_password(plain_password)

    # Act
    is_valid = verify_password(plain_password, hashed_password)

    # Assert
    assert is_valid is True


def test_create_access_token_and_verify_access_token_roundtrip(
    credentials_exception: HTTPException,
):
    # Arrange
    payload = {"user_id": 42, "sub": "alice@example.com"}

    # Act
    token = create_access_token(payload)
    token_data = verify_access_token(token, credentials_exception)

    # Assert
    assert token_data.id == 42
    assert token_data.email == "alice@example.com"


def test_verify_access_token_raises_for_expired_token(
    credentials_exception: HTTPException,
):
    # Arrange
    expired_token = create_access_token(
        {"user_id": 7, "sub": "alice@example.com"},
        expires_delta=timedelta(minutes=-1),
    )

    # Act & Assert
    with pytest.raises(HTTPException) as exc_info:
        verify_access_token(expired_token, credentials_exception)

    assert exc_info.value is credentials_exception
