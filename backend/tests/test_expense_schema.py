"""Unit tests for expense request schemas."""

from datetime import date
from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.schemas.expense_schema import ExpenseCreate


def test_expense_create_accepts_valid_expense_data():
    # Arrange
    expense_date = date(2026, 11, 20)
    raw_data = {
        "amount": Decimal("49.99"),
        "date": expense_date,
        "description": "Groceries",
        "category_id": 1,
    }

    # Act
    expense = ExpenseCreate(**raw_data)

    # Assert
    assert expense.amount == Decimal("49.99")
    assert expense.date == expense_date
    assert expense.description == "Groceries"
    assert expense.category_id == 1


def test_expense_create_rejects_non_positive_amount():
    # Arrange
    raw_data = {
        "amount": Decimal("0.00"),
        "date": date(2026, 11, 20),
        "description": "Zero amount",
        "category_id": 1,
    }

    # Act & Assert
    with pytest.raises(ValidationError):
        ExpenseCreate(**raw_data)


def test_expense_create_rejects_more_than_two_decimal_places():
    # Arrange
    raw_data = {
        "amount": Decimal("12.345"),
        "date": date(2026, 11, 20),
        "description": "Too many decimals",
        "category_id": 1,
    }

    # Act & Assert
    with pytest.raises(ValidationError):
        ExpenseCreate(**raw_data)
