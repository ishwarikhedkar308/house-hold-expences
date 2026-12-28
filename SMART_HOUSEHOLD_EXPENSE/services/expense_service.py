"""Business logic for household expense management."""

from datetime import date, datetime

from models.expense_model import ExpenseRepository


class ExpenseService:
    """Validates and manages household expenses."""

    def __init__(self, repository=None):
        self.repository = repository or ExpenseRepository()

    def add_expense(self, data):
        required = ("title", "category", "amount", "date")

        for field in required:
            if field not in data or data[field] in (None, ""):
                raise ValueError(f"{field} is required.")

        try:
            amount = float(data["amount"])
        except (TypeError, ValueError):
            raise ValueError("Expense amount must be a valid number.")

        if amount <= 0:
            raise ValueError("Expense amount must be greater than zero.")

        if not str(data["title"]).strip():
            raise ValueError("Expense title cannot be empty.")

        if not str(data["category"]).strip():
            raise ValueError("Expense category cannot be empty.")

        try:
            datetime.strptime(data["date"], "%Y-%m-%d")
        except (TypeError, ValueError):
            raise ValueError("Expense date must use YYYY-MM-DD format.")

        expense = dict(data)
        expense["title"] = str(data["title"]).strip()
        expense["category"] = str(data["category"]).strip()
        expense["amount"] = amount
        expense["payment_method"] = data.get("payment_method", "Other")
        expense["notes"] = data.get("notes", "")

        return self.repository.add_expense(expense)

    def get_all_expenses(self):
        return self.repository.get_all_expenses()

    def get_expense_by_id(self, expense_id):
        return self.repository.get_expense_by_id(expense_id)

    def update_expense(self, expense_id, data):
        if not self.repository.get_expense_by_id(expense_id):
            raise ValueError("Expense not found.")

        if "amount" in data:
            try:
                amount = float(data["amount"])
            except (TypeError, ValueError):
                raise ValueError("Expense amount must be a valid number.")

            if amount <= 0:
                raise ValueError("Expense amount must be greater than zero.")

            data = {**data, "amount": amount}

        if "date" in data:
            try:
                datetime.strptime(data["date"], "%Y-%m-%d")
            except (TypeError, ValueError):
                raise ValueError("Expense date must use YYYY-MM-DD format.")

        return self.repository.update_expense(expense_id, data)

    def delete_expense(self, expense_id):
        if not self.repository.get_expense_by_id(expense_id):
            raise ValueError("Expense not found.")

        return self.repository.delete_expense(expense_id)

    def search_expenses(self, keyword):
        return self.repository.search_expenses(keyword)


# Module-level functions used by ui/service_gateway.py

_default_service = ExpenseService()


def add_expense(payload):
    return _default_service.add_expense(payload)


def list_expenses(filters=None):
    expenses = _default_service.get_all_expenses()

    if filters:
        expenses = [
            expense for expense in expenses
            if all(
                str(expense.get(key, "")).lower() == str(value).lower()
                for key, value in filters.items()
            )
        ]

    return expenses
def delete_expense(expense_id):
    return _default_service.delete_expense(expense_id)

def delete_expense(expense_id):
    return _default_service.delete_expense(expense_id)

def delete_expense(expense_id):
    return _default_service.delete_expense(expense_id)
