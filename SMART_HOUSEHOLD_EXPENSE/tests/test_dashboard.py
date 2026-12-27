
from datetime import date, timedelta

import pytest

from database import db_connection
from database.db_setup import initialize_database
from services.dashboard_service import get_dashboard_summary


@pytest.fixture
def dashboard_db(tmp_path, monkeypatch):
    database_dir = tmp_path / "data"
    database_path = database_dir / "dashboard_test.db"

    monkeypatch.setattr(db_connection, "DATABASE_DIR", database_dir)
    monkeypatch.setattr(db_connection, "DATABASE_PATH", database_path)

    initialize_database()
    return database_path


def test_dashboard_monthly_totals(dashboard_db):
    today = date.today().isoformat()

    db_connection.execute(
        "INSERT INTO income (source, amount, date) VALUES (?, ?, ?)",
        ("Salary", 30000, today),
    )

    db_connection.execute(
        """INSERT INTO expenses
        (title, category, amount, date)
        VALUES (?, ?, ?, ?)""",
        ("Groceries", "Food", 1000, today),
    )

    result = get_dashboard_summary()

    assert result["monthly_income"] == 30000
    assert result["monthly_expenses"] == 1000
    assert result["balance"] == 29000


def test_dashboard_expense_breakdown(dashboard_db):
    today = date.today().isoformat()

    db_connection.execute(
        """INSERT INTO expenses
        (title, category, amount, date)
        VALUES (?, ?, ?, ?)""",
        ("Food shopping", "Groceries", 500, today),
    )

    result = get_dashboard_summary()

    assert result["expense_breakdown"][0]["category"] == "Groceries"
    assert result["expense_breakdown"][0]["amount"] == 500


def test_dashboard_shows_overdue_bill(dashboard_db):
    overdue_date = (date.today() - timedelta(days=2)).isoformat()

    db_connection.execute(
        """INSERT INTO bills
        (bill_name, amount, due_date, category, status)
        VALUES (?, ?, ?, ?, ?)""",
        ("Old Electricity Bill", 1200, overdue_date, "Utilities", "unpaid"),
    )

    result = get_dashboard_summary()

    assert len(result["upcoming_bills"]) == 1
    assert result["upcoming_bills"][0]["status"] == "Overdue"


def test_dashboard_shows_upcoming_bill(dashboard_db):
    due_date = (date.today() + timedelta(days=2)).isoformat()

    db_connection.execute(
        """INSERT INTO bills
        (bill_name, amount, due_date, category, status)
        VALUES (?, ?, ?, ?, ?)""",
        ("Internet Bill", 900, due_date, "Utilities", "unpaid"),
    )

    result = get_dashboard_summary()

    assert result["upcoming_bills"][0]["status"] == "Due soon"


def test_dashboard_excludes_paid_bills(dashboard_db):
    due_date = (date.today() + timedelta(days=1)).isoformat()

    db_connection.execute(
        """INSERT INTO bills
        (bill_name, amount, due_date, category, status)
        VALUES (?, ?, ?, ?, ?)""",
        ("Paid Electricity", 1000, due_date, "Utilities", "paid"),
    )

    result = get_dashboard_summary()

    assert result["upcoming_bills"] == []
