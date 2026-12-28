
from datetime import date

import pytest

from database import db_connection
from database.db_setup import initialize_database
from services.report_service import get_monthly_report


@pytest.fixture
def reports_db(tmp_path, monkeypatch):
    database_dir = tmp_path / "data"
    database_path = database_dir / "reports_test.db"

    monkeypatch.setattr(db_connection, "DATABASE_DIR", database_dir)
    monkeypatch.setattr(db_connection, "DATABASE_PATH", database_path)

    initialize_database()
    return database_path


def test_monthly_report_totals(reports_db):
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

    result = get_monthly_report(today[:4], today[5:7])

    assert result["income"] == 30000
    assert result["expenses"] == 1000
    assert result["balance"] == 29000


def test_monthly_report_category_breakdown(reports_db):
    today = date.today().isoformat()

    db_connection.execute(
        """INSERT INTO expenses
        (title, category, amount, date)
        VALUES (?, ?, ?, ?)""",
        ("Food shopping", "Groceries", 500, today),
    )

    result = get_monthly_report(today[:4], today[5:7])

    assert result["category_breakdown"][0]["category"] == "Groceries"
    assert result["category_breakdown"][0]["amount"] == 500


def test_monthly_report_empty_month(reports_db):
    result = get_monthly_report(2025, 1)

    assert result["income"] == 0
    assert result["expenses"] == 0
    assert result["balance"] == 0
    assert result["category_breakdown"] == []


def test_monthly_report_rejects_invalid_month(reports_db):
    with pytest.raises(ValueError):
        get_monthly_report(2026, 13)


def test_monthly_report_rejects_invalid_year(reports_db):
    with pytest.raises(ValueError):
        get_monthly_report("invalid", 1)
