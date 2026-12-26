"""Business logic for household income management."""

from datetime import datetime

from models.income_model import IncomeRepository


class IncomeService:
    """Validates and manages household income."""

    def __init__(self, repository=None):
        self.repository = repository or IncomeRepository()

    def add_income(self, data):
        required = ("source", "amount", "date")

        for field in required:
            if field not in data or data[field] in (None, ""):
                raise ValueError(f"{field} is required.")

        source = str(data["source"]).strip()

        if not source:
            raise ValueError("Income source cannot be empty.")

        try:
            amount = float(data["amount"])
        except (TypeError, ValueError):
            raise ValueError("Income amount must be a valid number.")

        if amount <= 0:
            raise ValueError("Income amount must be greater than zero.")

        try:
            datetime.strptime(data["date"], "%Y-%m-%d")
        except (TypeError, ValueError):
            raise ValueError("Income date must use YYYY-MM-DD format.")

        income = dict(data)
        income["source"] = source
        income["amount"] = amount
        income["notes"] = data.get("notes", "")

        return self.repository.add_income(income)

    def get_all_income(self):
        return self.repository.get_all_income()

    def get_income_by_id(self, income_id):
        return self.repository.get_income_by_id(income_id)

    def update_income(self, income_id, data):
        if not self.repository.get_income_by_id(income_id):
            raise ValueError("Income record not found.")

        updates = dict(data)

        if "amount" in updates:
            try:
                updates["amount"] = float(updates["amount"])
            except (TypeError, ValueError):
                raise ValueError("Income amount must be a valid number.")

            if updates["amount"] <= 0:
                raise ValueError("Income amount must be greater than zero.")

        if "source" in updates:
            updates["source"] = str(updates["source"]).strip()
            if not updates["source"]:
                raise ValueError("Income source cannot be empty.")

        if "date" in updates:
            try:
                datetime.strptime(updates["date"], "%Y-%m-%d")
            except (TypeError, ValueError):
                raise ValueError("Income date must use YYYY-MM-DD format.")

        return self.repository.update_income(income_id, updates)

    def delete_income(self, income_id):
        if not self.repository.get_income_by_id(income_id):
            raise ValueError("Income record not found.")

        return self.repository.delete_income(income_id)

    def search_income(self, keyword):
        return self.repository.search_income(keyword)


# Functions used by ui/service_gateway.py

_default_service = IncomeService()


def add_income(payload):
    return _default_service.add_income(payload)


def list_income(filters=None):
    records = _default_service.get_all_income()

    if filters:
        records = [
            record for record in records
            if all(
                str(record.get(key, "")).lower() == str(value).lower()
                for key, value in filters.items()
            )
        ]

    return records