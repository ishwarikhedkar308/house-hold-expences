# Smart Household Expense and Bill Reminder — Person 1 Frontend

PySide6 frontend only. No database, schema, or business logic is implemented here.

## Run
```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python main.py
```

## Service integration contract
The UI calls only `ui/service_gateway.py`. Confirm these signatures with Person 2/3,
implement them in the existing `services/` package, then set `USE_MOCK_DATA = False`.

- `services.dashboard_service.get_dashboard_summary()` -> dict:
  `monthly_income`, `monthly_expenses`, `balance`, `upcoming_bills` list,
  `recent_transactions` list, `expense_breakdown` list of `{category, amount}`.
- `services.expense_service.list_expenses(filters=None)`, `add_expense(payload)`
- `services.income_service.list_income(filters=None)`, `add_income(payload)`
- `services.bill_service.list_bills(filters=None)`, `add_bill(payload)`
- `services.budget_service.list_budgets()`, `add_budget(payload)`
- `services.report_service.get_monthly_report(year, month)` -> dict with
  `income`, `expenses`, `balance`, `category_breakdown`.
- `services.settings_service.get_settings()`, `save_settings(payload)`

Expected record keys:
Expense: `date`, `title`, `category`, `amount`, `payment_method`, `notes`.
Income: `date`, `source`, `amount`, `notes`.
Bill: `name`, `due_date`, `amount`, `status`, `category`.
Budget: `category`, `limit`, `spent`.
All amounts are numeric INR.

## Ownership / integration
Person 1 owns `main.py`, `config.py`, `ui/`, `assets/`, requirements and this README.
Do not replace `database/`, `models/`, `services/`, `notifications/`, `utils/`,
`reports/`, or `tests/`. If backend naming differs, edit only the gateway mappings
after agreement with the backend developers.
