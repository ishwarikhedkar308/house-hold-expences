
import sqlite3

import pytest

from database import db_connection
from database.db_setup import initialize_database


@pytest.fixture
def temporary_database(tmp_path, monkeypatch):
    """Use a separate temporary database for each test."""
    database_dir = tmp_path / "data"
    database_path = database_dir / "test_household.db"

    monkeypatch.setattr(db_connection, "DATABASE_DIR", database_dir)
    monkeypatch.setattr(db_connection, "DATABASE_PATH", database_path)

    initialize_database()

    return database_path


def test_database_connection(temporary_database):
    connection = db_connection.get_connection()

    try:
        assert isinstance(connection, sqlite3.Connection)
        assert connection.execute("PRAGMA foreign_keys").fetchone()[0] == 1
    finally:
        connection.close()


def test_required_tables_exist(temporary_database):
    expected_tables = {
        "categories",
        "expenses",
        "income",
        "bills",
        "budgets",
        "settings",
        "schema_migrations",
    }

    with db_connection.database_connection() as connection:
        rows = connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table'"
        ).fetchall()

    actual_tables = {row["name"] for row in rows}

    assert expected_tables.issubset(actual_tables)


def test_default_settings_exist(temporary_database):
    settings = db_connection.fetch_one(
        "SELECT * FROM settings WHERE id = 1"
    )

    assert settings is not None
    assert settings["household_name"] == "My Household"
    assert settings["monthly_budget"] == 50000
    assert settings["reminder_days"] == 3


def test_migration_version_recorded(temporary_database):
    versions = db_connection.fetch_all(
        "SELECT version FROM schema_migrations"
    )

    assert [row["version"] for row in versions] == [1]


def test_database_initialization_is_repeatable(temporary_database):
    initialize_database()
    initialize_database()

    versions = db_connection.fetch_all(
        "SELECT version FROM schema_migrations"
    )

    assert [row["version"] for row in versions] == [1]

    settings_count = db_connection.fetch_one(
        "SELECT COUNT(*) AS total FROM settings"
    )

    assert settings_count["total"] == 1
