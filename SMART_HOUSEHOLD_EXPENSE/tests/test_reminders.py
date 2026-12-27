from datetime import date, timedelta

import pytest

from database import db_connection
from database.db_setup import initialize_database
from services.reminder_service import get_bill_reminders


@pytest.fixture
def reminder_db(tmp_path, monkeypatch):
    database_dir = tmp_path / "data"
    database_path = database_dir / "reminder_test.db"

    monkeypatch.setattr(db_connection, "DATABASE_DIR", database_dir)
    monkeypatch.setattr(db_connection, "DATABASE_PATH", database_path)

    initialize_database()
    return database_path


def add_test_bill(name, due_date, status="unpaid"):
    db_connection.execute(
        """
        INSERT INTO bills (bill_name, category, amount, due_date, status)
        VALUES (?, ?, ?, ?, ?)
        """,
        (name, "Utilities", 1000, due_date, status),
    )


def test_overdue_bill_is_detected(reminder_db):
    yesterday = (date.today() - timedelta(days=1)).isoformat()
    add_test_bill("Overdue Bill", yesterday)

    reminders = get_bill_reminders()

    assert any(
        bill["name"] == "Overdue Bill"
        and bill["status"] == "Overdue"
        for bill in reminders
    )


def test_due_today_bill_is_detected(reminder_db):
    today = date.today().isoformat()
    add_test_bill("Today's Bill", today)

    reminders = get_bill_reminders()

    assert any(
        bill["name"] == "Today's Bill"
        and bill["status"] == "Due today"
        for bill in reminders
    )


def test_due_soon_bill_is_detected(reminder_db):
    future_date = (date.today() + timedelta(days=2)).isoformat()
    add_test_bill("Upcoming Bill", future_date)

    reminders = get_bill_reminders()

    assert any(
        bill["name"] == "Upcoming Bill"
        and bill["status"] == "Due soon"
        for bill in reminders
    )


def test_paid_bill_is_excluded(reminder_db):
    today = date.today().isoformat()
    add_test_bill("Paid Bill", today, "paid")

    reminders = get_bill_reminders()

    assert not any(
        bill["name"] == "Paid Bill"
        for bill in reminders
    )


def test_negative_reminder_days_are_rejected(reminder_db):
    with pytest.raises(ValueError):
        get_bill_reminders(-1)


def test_invalid_reminder_days_are_rejected(reminder_db):
    with pytest.raises(ValueError):
        get_bill_reminders("invalid")