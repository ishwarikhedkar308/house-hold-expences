# Smart Household Expense — Person 1 Frontend

## Run
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Notes
- The UI currently uses isolated mock data in `ui/service_bridge.py`.
- No database connection, schema, or business rules are implemented here.
- Set `MOCK_MODE = False` only after replacing the example service imports/calls with the team's agreed service API.
- Pages use `ui.service_bridge`; do not call SQLite directly from widgets.
- Matplotlib is used for dashboard and report category charts.

## Expected service API
See `ui/service_bridge.py` for the exact UI-facing contract. The UI expects:
`summary`, `list_expenses`, `list_income`, `list_bills`, `list_budgets`,
`create_expense`, `create_income`, `create_bill`, `create_budget`,
`list_reports`, `get_settings`, and `save_settings`.

## Integration
1. Keep `main.py`, `config.py`, `assets/`, and `ui/` from Person 1.
2. Person 2/3 keep ownership of `database/`, `models/`, `services/`, `notifications/`, `utils/`, and `reports/`.
3. Agree on payload keys and return shapes before wiring services.
4. Update only `ui/service_bridge.py` to import and adapt the real service functions.
5. Run from the project root so `ui` and `config` imports resolve.
