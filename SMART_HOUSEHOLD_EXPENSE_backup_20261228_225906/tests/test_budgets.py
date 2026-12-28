import pytest

from services.budget_service import BudgetService


class FakeBudgetRepository:

    def __init__(self):
        self.budgets = {}
        self.next_id = 1

    def add_budget(self, data):
        budget = dict(data)
        budget["id"] = self.next_id
        self.budgets[self.next_id] = budget
        self.next_id += 1
        return budget["id"]

    def get_budget_by_id(self, budget_id):
        return self.budgets.get(budget_id)

    def get_budget_by_category(self, category):
        for budget in self.budgets.values():
            if budget["category"].lower() == category.lower():
                return budget
        return None

    def get_all_budgets(self):
        return list(self.budgets.values())

    def update_budget(self, budget_id, data):
        self.budgets[budget_id].update(data)
        return True

    def delete_budget(self, budget_id):
        del self.budgets[budget_id]
        return True


def test_add_budget():
    repo = FakeBudgetRepository()
    service = BudgetService(repo)

    budget_id = service.add_budget({
        "category": "Groceries",
        "limit": 12000,
    })

    assert budget_id == 1


def test_get_all_budgets():
    repo = FakeBudgetRepository()
    service = BudgetService(repo)

    service.add_budget({"category": "Groceries", "limit": 12000})

    assert len(service.get_all_budgets()) == 1


def test_update_budget():
    repo = FakeBudgetRepository()
    service = BudgetService(repo)

    budget_id = service.add_budget({
        "category": "Groceries",
        "limit": 12000,
    })

    service.update_budget(budget_id, {"limit": 15000})

    assert service.get_budget_by_id(budget_id)["monthly_limit"] == 15000


def test_delete_budget():
    repo = FakeBudgetRepository()
    service = BudgetService(repo)

    budget_id = service.add_budget({
        "category": "Groceries",
        "limit": 12000,
    })

    service.delete_budget(budget_id)

    assert service.get_budget_by_id(budget_id) is None


def test_reject_negative_limit():
    service = BudgetService(FakeBudgetRepository())

    with pytest.raises(ValueError):
        service.add_budget({
            "category": "Groceries",
            "limit": -100,
        })


def test_reject_duplicate_category():
    service = BudgetService(FakeBudgetRepository())

    service.add_budget({"category": "Groceries", "limit": 12000})

    with pytest.raises(ValueError):
        service.add_budget({"category": "groceries", "limit": 15000})