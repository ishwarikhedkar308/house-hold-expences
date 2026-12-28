
import pytest

from database import db_connection
from database.db_setup import initialize_database
from services.settings_service import get_settings, save_settings


@pytest.fixture
def settings_db(tmp_path, monkeypatch):
    database_dir = tmp_path / "data"
    database_path = database_dir / "settings_test.db"

    monkeypatch.setattr(db_connection, "DATABASE_DIR", database_dir)
    monkeypatch.setattr(db_connection, "DATABASE_PATH", database_path)

    initialize_database()
    return database_path


def test_get_default_settings(settings_db):
    settings = get_settings()

    assert settings["household_name"] == "My Household"
    assert settings["monthly_budget"] == 50000
    assert settings["reminder_days"] == 3


def test_save_settings(settings_db):
    result = save_settings({
        "household_name": "Test Household",
        "monthly_budget": 60000,
        "reminder_days": 5,
    })

    assert result["household_name"] == "Test Household"
    assert result["monthly_budget"] == 60000
    assert result["reminder_days"] == 5


def test_settings_persist_after_saving(settings_db):
    save_settings({
        "household_name": "Family Home",
        "monthly_budget": 75000,
        "reminder_days": 7,
    })

    settings = get_settings()

    assert settings["household_name"] == "Family Home"
    assert settings["monthly_budget"] == 75000


def test_reject_empty_household_name(settings_db):
    with pytest.raises(ValueError):
        save_settings({
            "household_name": " ",
            "monthly_budget": 50000,
            "reminder_days": 3,
        })


def test_reject_negative_monthly_budget(settings_db):
    with pytest.raises(ValueError):
        save_settings({
            "household_name": "Test",
            "monthly_budget": -100,
            "reminder_days": 3,
        })


def test_reject_negative_reminder_days(settings_db):
    with pytest.raises(ValueError):
        save_settings({
            "household_name": "Test",
            "monthly_budget": 50000,
            "reminder_days": -1,
        })
