"""
UI-to-backend boundary.

Person 2/3: replace the import paths/function names below with the agreed service
API. Keep page code calling this bridge, not database code directly.

Expected return shapes:
- summary(): dict with monthly_income, monthly_expenses, balance, upcoming_bills,
  recent_transactions, expense_breakdown
- list_expenses/list_income/list_bills/list_budgets(): list[dict]
- create_expense/create_income/create_bill/create_budget(payload): bool or record
- list_reports(): list[dict] (optional)
- get_settings()/save_settings(payload) (optional)

Until real services are connected, clearly-labelled mock data is returned.
"""
from datetime import date, timedelta
from typing import Any

MOCK_MODE = True  # Set False after wiring imports below.

# Example integration:
# from services.dashboard_service import get_dashboard_summary
# from services.expense_service import get_all_expenses, add_expense
# from services.income_service import get_all_income, add_income
# from services.bill_service import get_all_bills, add_bill
# from services.budget_service import get_all_budgets, add_budget

def _mock_transactions():
    return [
        {"date": date.today().isoformat(), "description": "Grocery shopping", "category": "Food", "type": "Expense", "amount": 2450},
        {"date": (date.today()-timedelta(days=1)).isoformat(), "description": "Monthly salary", "category": "Salary", "type": "Income", "amount": 42000},
        {"date": (date.today()-timedelta(days=2)).isoformat(), "description": "Electricity bill", "category": "Utilities", "type": "Expense", "amount": 1850},
        {"date": (date.today()-timedelta(days=3)).isoformat(), "description": "Fuel", "category": "Transport", "type": "Expense", "amount": 1200},
    ]

def summary() -> dict[str, Any]:
    if not MOCK_MODE:
        # return get_dashboard_summary()
        pass
    return {
        "monthly_income": 65000, "monthly_expenses": 28450, "balance": 36550,
        "upcoming_bills": [
            {"name": "Internet bill", "due_date": (date.today()+timedelta(days=2)).isoformat(), "amount": 999, "status": "Upcoming"},
            {"name": "Electricity", "due_date": (date.today()+timedelta(days=5)).isoformat(), "amount": 1850, "status": "Upcoming"},
            {"name": "House rent", "due_date": (date.today()+timedelta(days=8)).isoformat(), "amount": 12000, "status": "Upcoming"},
        ],
        "recent_transactions": _mock_transactions(),
        "expense_breakdown": {"Food": 8500, "Housing": 12000, "Transport": 3500, "Utilities": 2450, "Other": 2000},
    }

def list_expenses():
    return [x for x in _mock_transactions() if x["type"] == "Expense"]

def list_income():
    return [x for x in _mock_transactions() if x["type"] == "Income"]

def list_bills():
    return summary()["upcoming_bills"]

def list_budgets():
    return [
        {"category": "Food", "limit": 10000, "spent": 8500},
        {"category": "Transport", "limit": 5000, "spent": 3500},
        {"category": "Utilities", "limit": 4000, "spent": 2450},
    ]

def create_expense(payload): return _mock_create(payload, "Expense")
def create_income(payload): return _mock_create(payload, "Income")
def create_bill(payload): return _mock_create(payload, "Bill")
def create_budget(payload): return _mock_create(payload, "Budget")

def _mock_create(payload, kind):
    print(f"[MOCK ONLY] {kind} record; connect real service before production:", payload)
    return True

def list_reports():
    return []

def get_settings():
    return {"currency": "INR", "reminders": True, "notifications": True}

def save_settings(payload):
    print("[MOCK ONLY] Settings:", payload)
    return True
