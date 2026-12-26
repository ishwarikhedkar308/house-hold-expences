from datetime import date

import pytest

from services.income_service import IncomeService


class FakeIncomeRepository:

    def __init__(self):
        self.records = {}
        self.next_id = 1

    def add_income(self, data):
        record = dict(data)
        record["id"] = self.next_id
        self.records[self.next_id] = record
        self.next_id += 1
        return record["id"]

    def get_income_by_id(self, income_id):
        return self.records.get(income_id)

    def get_all_income(self):
        return list(self.records.values())

    def update_income(self, income_id, data):
        self.records[income_id].update(data)
        return True

    def delete_income(self, income_id):
        del self.records[income_id]
        return True

    def search_income(self, keyword):
        return [
            record for record in self.records.values()
            if keyword.lower() in record["source"].lower()
        ]


def sample_income():
    return {
        "source": "Monthly Salary",
        "amount": 30000,
        "date": date.today().isoformat(),
        "notes": "December salary",
    }


def test_add_income():
    repo = FakeIncomeRepository()
    service = IncomeService(repo)

    income_id = service.add_income(sample_income())

    assert income_id == 1
    assert len(service.get_all_income()) == 1


def test_get_income_by_id():
    repo = FakeIncomeRepository()
    service = IncomeService(repo)

    income_id = service.add_income(sample_income())

    assert service.get_income_by_id(income_id)["source"] == "Monthly Salary"


def test_update_income():
    repo = FakeIncomeRepository()
    service = IncomeService(repo)

    income_id = service.add_income(sample_income())
    service.update_income(income_id, {"amount": 35000})

    assert service.get_income_by_id(income_id)["amount"] == 35000


def test_delete_income():
    repo = FakeIncomeRepository()
    service = IncomeService(repo)

    income_id = service.add_income(sample_income())
    service.delete_income(income_id)

    assert service.get_income_by_id(income_id) is None


def test_reject_invalid_amount():
    repo = FakeIncomeRepository()
    service = IncomeService(repo)

    income = sample_income()
    income["amount"] = -100

    with pytest.raises(ValueError):
        service.add_income(income)


def test_reject_invalid_date():
    repo = FakeIncomeRepository()
    service = IncomeService(repo)

    income = sample_income()
    income["date"] = "26-12-2026"

    with pytest.raises(ValueError):
        service.add_income(income)