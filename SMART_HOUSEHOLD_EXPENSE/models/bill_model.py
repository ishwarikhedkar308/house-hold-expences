"""SQLite repository for household bills."""

from database.db_connection import execute, fetch_all, fetch_one


class BillRepository:
    """Handles database operations for bills."""

    def add_bill(self, data):
        bill_id = execute(
            """
            INSERT INTO bills
            (bill_name, amount, due_date, category, status,
             recurring_frequency)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                data["bill_name"],
                data["amount"],
                data["due_date"],
                data["category"],
                data.get("status", "unpaid"),
                data.get("recurring_frequency", "none"),
            ),
        )
        return bill_id

    def get_bill_by_id(self, bill_id):
        return fetch_one(
            "SELECT * FROM bills WHERE id = ?",
            (bill_id,),
        )

    def get_all_bills(self):
        return fetch_all(
            "SELECT * FROM bills ORDER BY due_date ASC, id DESC"
        )

    def update_bill(self, bill_id, data):
        allowed = {
            "bill_name", "amount", "due_date", "category",
            "status", "recurring_frequency", "paid_at"
        }
        updates = {key: value for key, value in data.items()
                   if key in allowed}

        if not updates:
            return False

        assignments = ", ".join(f"{key} = ?" for key in updates)
        values = list(updates.values()) + [bill_id]

        execute(
            f"UPDATE bills SET {assignments} WHERE id = ?",
            values,
        )
        return self.get_bill_by_id(bill_id) is not None

    def delete_bill(self, bill_id):
        execute("DELETE FROM bills WHERE id = ?", (bill_id,))
        return True

    def search_bills(self, keyword):
        return fetch_all(
            """
            SELECT * FROM bills
            WHERE LOWER(bill_name) LIKE ?
               OR LOWER(category) LIKE ?
            ORDER BY due_date ASC
            """,
            (f"%{keyword.lower()}%", f"%{keyword.lower()}%"),
        )

    def mark_bill_paid(self, bill_id, payment_date):
        execute(
            """
            UPDATE bills
            SET status = 'paid', paid_at = ?
            WHERE id = ?
            """,
            (payment_date, bill_id),
        )
        return self.get_bill_by_id(bill_id) is not None