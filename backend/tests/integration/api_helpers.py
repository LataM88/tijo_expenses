"""Facade over the HTTP API used to keep integration tests short and readable."""

from datetime import date

from fastapi.testclient import TestClient
from httpx import Response

DEFAULT_EMAIL = "latmic@example.com"
DEFAULT_PASSWORD = "Elson123!"


def register_user(
    client: TestClient,
    email: str = DEFAULT_EMAIL,
    password: str = DEFAULT_PASSWORD,
    first_name: str = "Michal",
) -> Response:
    return client.post(
        "/users/",
        json={"first_name": first_name, "email": email, "password": password},
    )


def login_user(
    client: TestClient,
    email: str = DEFAULT_EMAIL,
    password: str = DEFAULT_PASSWORD,
) -> Response:
    return client.post("/users/login", json={"email": email, "password": password})


def build_auth_headers(access_token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {access_token}"}


def create_category(
    client: TestClient, name: str = "Food", color: str = "#8B5CF6"
) -> Response:
    return client.post("/categories/", json={"name": name, "color": color})


def create_expense(
    client: TestClient,
    category_id: int,
    amount: str = "49.99",
    expense_date: date | None = None,
    description: str = "Groceries",
) -> Response:
    return client.post(
        "/expenses/",
        json={
            "amount": amount,
            "date": (expense_date or date.today()).isoformat(),
            "description": description,
            "category_id": category_id,
        },
    )
