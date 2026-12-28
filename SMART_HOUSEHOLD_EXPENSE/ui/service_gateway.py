"""UI adapter only. No database access or business logic."""

from importlib import import_module

USE_MOCK_DATA = False


def _call(module, function, *args, **kwargs):
    return getattr(import_module(module), function)(*args, **kwargs)


def _dashboard_mock():
    return {
        "monthly_income": 78500,
        "monthly_expenses": 42680,
        "balance": 35820,
        "upcoming_bills": [
            {"name": "Electricity", "due_date": "2026-12-28", "amount": 1850, "status": "Due soon"},
            {"name": "Internet", "due_date": "2026-12-30", "amount": 999, "status": "Upcoming"},
            {"name": "Rent", "due_date": "2027-01-01", "amount": 15000, "status": "Upcoming"},
        ],
        "recent_transactions": [
            {"date": "2026-12-26", "title": "Grocery shopping", "category": "Groceries", "amount": 2450, "type": "Expense"},
            {"date": "2026-12-25", "title": "Monthly salary", "category": "Salary", "amount": 65000, "type": "Income"},
            {"date": "2026-12-24", "title": "Fuel", "category": "Transport", "amount": 1800, "type": "Expense"},
        ],
        "expense_breakdown": [
            {"category": "Housing", "amount": 16000},
            {"category": "Groceries", "amount": 9500},
            {"category": "Transport", "amount": 6200},
            {"category": "Utilities", "amount": 4200},
            {"category": "Other", "amount": 6780},
        ],
    }


def dashboard_summary():
    return _dashboard_mock() if USE_MOCK_DATA else _call(
        "services.dashboard_service", "get_dashboard_summary"
    )


def list_records(kind, filters=None):
    if USE_MOCK_DATA:
        d = _dashboard_mock()
        demo = {
            "expenses": d["recent_transactions"],
            "income": [{"date": "2026-12-25", "source": "Salary", "amount": 65000, "notes": "Monthly salary"}],
            "bills": d["upcoming_bills"],
            "budgets": [{"category": "Groceries", "limit": 12000, "spent": 9500}],
        }
        return demo[kind]

    module = {
        "expenses": "services.expense_service",
        "income": "services.income_service",
        "bills": "services.bill_service",
        "budgets": "services.budget_service",
    }[kind]

    fn = "list_budgets" if kind == "budgets" else f"list_{kind}"
    return _call(
        module,
        fn,
        **({"filters": filters} if kind != "budgets" else {})
    )


def add_record(kind, payload):
    if USE_MOCK_DATA:
        return {"id": "demo", **payload}

    module = {
        "expenses": "services.expense_service",
        "income": "services.income_service",
        "bills": "services.bill_service",
        "budgets": "services.budget_service",
    }[kind]

    fn = {
        "expenses": "add_expense",
        "income": "add_income",
        "bills": "add_bill",
        "budgets": "add_budget",
    }[kind]

    return _call(module, fn, payload)


def delete_record(kind, record_id):
    if USE_MOCK_DATA:
        raise RuntimeError("Delete is unavailable while mock data is enabled.")

    if kind != "expenses":
        raise ValueError(f"Delete is not configured for {kind}.")

    return _call(
        "services.expense_service",
        "delete_expense",
        record_id,
    )


def monthly_report(year, month):
    if USE_MOCK_DATA:
        d = _dashboard_mock()
        return {
            "income": 78500,
            "expenses": 42680,
            "balance": 35820,
            "category_breakdown": d["expense_breakdown"],
        }

    return _call(
        "services.report_service",
        "get_monthly_report",
        year,
        month,
    )


def get_settings():
    if USE_MOCK_DATA:
        return {
            "household_name": "My Household",
            "monthly_budget": 50000,
            "reminder_days": 3,
        }

    return _call("services.settings_service", "get_settings")


def save_settings(payload):
    if USE_MOCK_DATA:
        return payload

    return _call(
        "services.settings_service",
        "save_settings",
        payload,
    )
