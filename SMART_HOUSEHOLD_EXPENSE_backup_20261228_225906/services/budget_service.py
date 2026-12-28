"""Business logic for household budget management."""

from models.budget_model import BudgetRepository


class BudgetService:

    def __init__(self, repository=None):
        self.repository = repository or BudgetRepository()

    @staticmethod
    def validate(data):
        category = str(data.get("category", "")).strip()

        if not category:
            raise ValueError("Budget category is required.")

        try:
            monthly_limit = float(
                data.get("monthly_limit", data.get("limit"))
            )
        except (TypeError, ValueError):
            raise ValueError("Budget limit must be a valid number.")

        if monthly_limit < 0:
            raise ValueError("Budget limit cannot be negative.")

        return {
            "category": category,
            "monthly_limit": monthly_limit,
        }

    def add_budget(self, data):
        budget = self.validate(data)

        if self.repository.get_budget_by_category(
            budget["category"]
        ):
            raise ValueError("A budget already exists for this category.")

        return self.repository.add_budget(budget)

    def get_all_budgets(self):
        return self.repository.get_all_budgets()

    def get_budget_by_id(self, budget_id):
        return self.repository.get_budget_by_id(budget_id)

    def update_budget(self, budget_id, data):
        if not self.repository.get_budget_by_id(budget_id):
            raise ValueError("Budget not found.")

        updates = {}

        if "category" in data:
            category = str(data["category"]).strip()
            if not category:
                raise ValueError("Budget category cannot be empty.")

            existing = self.repository.get_budget_by_category(category)
            if existing and existing["id"] != budget_id:
                raise ValueError("A budget already exists for this category.")

            updates["category"] = category

        if "monthly_limit" in data or "limit" in data:
            try:
                limit = float(data.get("monthly_limit", data.get("limit")))
            except (TypeError, ValueError):
                raise ValueError("Budget limit must be a valid number.")

            if limit < 0:
                raise ValueError("Budget limit cannot be negative.")

            updates["monthly_limit"] = limit

        return self.repository.update_budget(budget_id, updates)

    def delete_budget(self, budget_id):
        if not self.repository.get_budget_by_id(budget_id):
            raise ValueError("Budget not found.")

        return self.repository.delete_budget(budget_id)


_default_service = BudgetService()


def add_budget(payload):
    return _default_service.add_budget(payload)


def list_budgets():
    budgets = _default_service.get_all_budgets()

    # Match the names expected by the existing UI.
    for budget in budgets:
        budget["limit"] = budget["monthly_limit"]

    return budgets