"""SQLite repository for household expenses."""

from database.db_connection import execute, fetch_all, fetch_one


class ExpenseRepository:
    """Handles database operations for expenses."""

    def add_expense(self, data):
        return execute(
            """
            INSERT INTO expenses
            (title, category, amount, payment_method, date, notes)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                data["title"],
                data["category"],
                data["amount"],
                data.get("payment_method", "Other"),
                data["date"],
                data.get("notes", ""),
            ),
        )

    def get_expense_by_id(self, expense_id):
        return fetch_one(
            "SELECT * FROM expenses WHERE id = ?",
            (expense_id,),
        )

    def get_all_expenses(self):
        return fetch_all(
            "SELECT * FROM expenses ORDER BY date DESC, id DESC"
        )

    def update_expense(self, expense_id, data):
        allowed = {
            "title", "category", "amount",
            "payment_method", "date", "notes",
        }
        updates = {
            key: value
            for key, value in data.items()
            if key in allowed
        }

        if not updates:
            return False

        assignments = ", ".join(
            f"{key} = ?" for key in updates
        )
        values = list(updates.values()) + [expense_id]

        execute(
            f"UPDATE expenses SET {assignments} WHERE id = ?",
            values,
        )

        return self.get_expense_by_id(expense_id) is not None

    def delete_expense(self, expense_id):
        execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,),
        )
        return True

    def search_expenses(self, keyword):
        search_term = f"%{keyword.lower()}%"

        return fetch_all(
            """
            SELECT * FROM expenses
            WHERE LOWER(title) LIKE ?
               OR LOWER(category) LIKE ?
               OR LOWER(notes) LIKE ?
            ORDER BY date DESC
            """,
            (search_term, search_term, search_term),
        )