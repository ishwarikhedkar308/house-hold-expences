"""SQLite repository for household budgets."""

from database.db_connection import execute, fetch_all, fetch_one


class BudgetRepository:

    def add_budget(self, data):
        return execute(
            """
            INSERT INTO budgets (category, monthly_limit)
            VALUES (?, ?)
            """,
            (data["category"], data["monthly_limit"]),
        )

    def get_budget_by_id(self, budget_id):
        return fetch_one(
            "SELECT * FROM budgets WHERE id = ?",
            (budget_id,),
        )

    def get_budget_by_category(self, category):
        return fetch_one(
            "SELECT * FROM budgets WHERE LOWER(category) = LOWER(?)",
            (category,),
        )

    def get_all_budgets(self):
        return fetch_all(
            """
            SELECT
                b.id,
                b.category,
                b.monthly_limit,
                COALESCE(SUM(e.amount), 0) AS spent
            FROM budgets b
            LEFT JOIN expenses e
                ON LOWER(e.category) = LOWER(b.category)
                AND strftime('%Y-%m', e.date) =
                    strftime('%Y-%m', 'now', 'localtime')
            GROUP BY b.id, b.category, b.monthly_limit
            ORDER BY b.category
            """
        )

    def update_budget(self, budget_id, data):
        allowed = {"category", "monthly_limit"}
        updates = {
            key: value for key, value in data.items()
            if key in allowed
        }

        if not updates:
            return False

        assignments = ", ".join(
            f"{key} = ?" for key in updates
        )
        values = list(updates.values()) + [budget_id]

        execute(
            f"UPDATE budgets SET {assignments} WHERE id = ?",
            values,
        )

        return self.get_budget_by_id(budget_id) is not None

    def delete_budget(self, budget_id):
        execute(
            "DELETE FROM budgets WHERE id = ?",
            (budget_id,),
        )
        return True