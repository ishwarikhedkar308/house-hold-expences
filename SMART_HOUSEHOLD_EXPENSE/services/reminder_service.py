
"""Bill reminder service."""

from datetime import date

from database.db_connection import fetch_all
from services.settings_service import get_settings


def get_bill_reminders(days=None):
    """Return unpaid bills that are overdue or due soon."""

    if days is None:
        days = get_settings()["reminder_days"]

    try:
        days = int(days)
    except (TypeError, ValueError):
        raise ValueError("Reminder days must be a valid number.")

    if days < 0:
        raise ValueError("Reminder days cannot be negative.")

    today = date.today().isoformat()

    bills = fetch_all(
        """
        SELECT
            id,
            bill_name AS name,
            due_date,
            amount,
            category
        FROM bills
        WHERE LOWER(status) = 'unpaid'
          AND due_date <= date(?, '+' || ? || ' days')
        ORDER BY due_date ASC
        """,
        (today, days),
    )

    for bill in bills:
        if bill["due_date"] < today:
            bill["status"] = "Overdue"
        elif bill["due_date"] == today:
            bill["status"] = "Due today"
        else:
            bill["status"] = "Due soon"

    return bills


def list_bill_reminders(days=None):
    """Alias for retrieving bill reminders."""
    return get_bill_reminders(days)
