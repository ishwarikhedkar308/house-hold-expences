
"""Household application settings service."""

from database.db_connection import fetch_one, execute


DEFAULT_SETTINGS = {
    "household_name": "My Household",
    "monthly_budget": 50000,
    "reminder_days": 3,
}


def get_settings():
    """Retrieve household settings."""

    settings = fetch_one(
        """
        SELECT household_name, monthly_budget, reminder_days
        FROM settings
        WHERE id = 1
        """
    )

    if settings is None:
        return DEFAULT_SETTINGS.copy()

    return settings


def save_settings(payload):
    """Save or update household settings."""

    household_name = str(
        payload.get("household_name", DEFAULT_SETTINGS["household_name"])
    ).strip()

    if not household_name:
        raise ValueError("Household name cannot be empty.")

    try:
        monthly_budget = float(
            payload.get("monthly_budget", DEFAULT_SETTINGS["monthly_budget"])
        )
        reminder_days = int(
            payload.get("reminder_days", DEFAULT_SETTINGS["reminder_days"])
        )
    except (TypeError, ValueError):
        raise ValueError("Budget and reminder days must be valid numbers.")

    if monthly_budget < 0:
        raise ValueError("Monthly budget cannot be negative.")

    if reminder_days < 0:
        raise ValueError("Reminder days cannot be negative.")

    execute(
        """
        INSERT INTO settings (
            id, household_name, monthly_budget, reminder_days
        )
        VALUES (1, ?, ?, ?)
        ON CONFLICT(id) DO UPDATE SET
            household_name = excluded.household_name,
            monthly_budget = excluded.monthly_budget,
            reminder_days = excluded.reminder_days
        """,
        (household_name, monthly_budget, reminder_days),
    )

    return get_settings()
