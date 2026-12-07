"""Global test configuration.

Environment variables are set before any application module is imported,
so the settings object never depends on a real `.env` file or a running database.
"""

import os

os.environ["DATABASE_URL"] = "postgresql://test:test@localhost:5432/test_db"
os.environ["SECRET_KEY"] = "unit-test-secret-key-with-sufficient-length-1234"
os.environ["ALGORITHM"] = "HS256"
os.environ["ACCESS_TOKEN_EXPIRE_MINUTES"] = "30"

import pytest  # noqa: E402
from fastapi import HTTPException, status  # noqa: E402


@pytest.fixture
def credentials_exception() -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid credentials",
    )
