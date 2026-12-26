"""SQLite repository for household income."""

from database.db_connection import execute, fetch_all, fetch_one


class IncomeRepository:
    """Handles database operations for income records."""

    def add_income(self, data):
        return execute(
            """
            INSERT INTO income (source, amount, date, notes)
            VALUES (?, ?, ?, ?)
            """,
            (
                data["source"],
                data["amount"],
                data["date"],
                data.get("notes", ""),
            ),
        )

    def get_income_by_id(self, income_id):
        return fetch_one(
            "SELECT * FROM income WHERE id = ?",
            (income_id,),
        )

    def get_all_income(self):
        return fetch_all(
            "SELECT * FROM income ORDER BY date DESC, id DESC"
        )

    def update_income(self, income_id, data):
        allowed = {"source", "amount", "date", "notes"}
        updates = {
            key: value for key, value in data.items()
            if key in allowed
        }

        if not updates:
            return False

        assignments = ", ".join(
            f"{key} = ?" for key in updates
        )
        values = list(updates.values()) + [income_id]

        execute(
            f"UPDATE income SET {assignments} WHERE id = ?",
            values,
        )

        return self.get_income_by_id(income_id) is not None

    def delete_income(self, income_id):
        execute(
            "DELETE FROM income WHERE id = ?",
            (income_id,),
        )
        return True

    def search_income(self, keyword):
        term = f"%{keyword.lower()}%"

        return fetch_all(
            """
            SELECT * FROM income
            WHERE LOWER(source) LIKE ?
               OR LOWER(notes) LIKE ?
            ORDER BY date DESC
            """,
            (term, term),
        )