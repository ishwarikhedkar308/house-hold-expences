from datetime import date

import pytest

from services.expense_service import ExpenseService


class FakeExpenseRepository:

    def __init__(self):
        self.expenses = {}
        self.next_id = 1

    def add_expense(self, data):
        expense = dict(data)
        expense["id"] = self.next_id
        self.expenses[self.next_id] = expense
        self.next_id += 1
        return expense["id"]

    def get_expense_by_id(self, expense_id):
        return self.expenses.get(expense_id)

    def get_all_expenses(self):
        return list(self.expenses.values())

    def update_expense(self, expense_id, data):
        self.expenses[expense_id].update(data)
        return True

    def delete_expense(self, expense_id):
        del self.expenses[expense_id]
        return True

    def search_expenses(self, keyword):
        return [
            expense for expense in self.expenses.values()
            if keyword.lower() in expense["title"].lower()
        ]


def sample_expense():
    return {
        "title": "Grocery Shopping",
        "category": "Groceries",
        "amount": 1500,
        "payment_method": "Cash",
        "date": date.today().isoformat(),
        "notes": "Weekly groceries",
    }


def test_add_expense():
    repo = FakeExpenseRepository()
    service = ExpenseService(repo)

    expense_id = service.add_expense(sample_expense())

    assert expense_id == 1
    assert len(service.get_all_expenses()) == 1


def test_get_expense_by_id():
    repo = FakeExpenseRepository()
    service = ExpenseService(repo)

    expense_id = service.add_expense(sample_expense())

    expense = service.get_expense_by_id(expense_id)

    assert expense["title"] == "Grocery Shopping"


def test_update_expense():
    repo = FakeExpenseRepository()
    service = ExpenseService(repo)

    expense_id = service.add_expense(sample_expense())
    service.update_expense(expense_id, {"amount": 2000})

    assert service.get_expense_by_id(expense_id)["amount"] == 2000


def test_delete_expense():
    repo = FakeExpenseRepository()
    service = ExpenseService(repo)

    expense_id = service.add_expense(sample_expense())
    service.delete_expense(expense_id)

    assert service.get_expense_by_id(expense_id) is None


def test_reject_invalid_amount():
    repo = FakeExpenseRepository()
    service = ExpenseService(repo)

    expense = sample_expense()
    expense["amount"] = -500

    with pytest.raises(ValueError):
        service.add_expense(expense)


def test_reject_invalid_date():
    repo = FakeExpenseRepository()
    service = ExpenseService(repo)

    expense = sample_expense()
    expense["date"] = "26-12-2026"

    with pytest.raises(ValueError):
        service.add_expense(expense)