
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from config import PROJECT_ROOT

DATABASE_DIR = PROJECT_ROOT / "data"
DATABASE_PATH = DATABASE_DIR / "smart_household.db"


def get_connection():
    """Create and return a SQLite connection."""
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA journal_mode = WAL")
    return connection


@contextmanager
def database_connection():
    """Provide a connection and automatically commit or roll back."""
    connection = get_connection()
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def fetch_all(query, parameters=()):
    with database_connection() as connection:
        rows = connection.execute(query, parameters).fetchall()
        return [dict(row) for row in rows]


def fetch_one(query, parameters=()):
    with database_connection() as connection:
        row = connection.execute(query, parameters).fetchone()
        return dict(row) if row else None


def execute(query, parameters=()):
    with database_connection() as connection:
        cursor = connection.execute(query, parameters)
        return cursor.lastrowid
