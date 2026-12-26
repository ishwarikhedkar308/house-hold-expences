"""Dashboard data and summary service."""

from datetime import date

from database.db_connection import fetch_all, fetch_one


def get_dashboard_summary():
    today = date.today()
    month = today.strftime("%Y-%m")

    income_result = fetch_one(
        """
        SELECT COALESCE(SUM(amount), 0) AS total
        FROM income
        WHERE strftime('%Y-%m', date) = ?
        """,
        (month,),
    )

    expense_result = fetch_one(
        """
        SELECT COALESCE(SUM(amount), 0) AS total
        FROM expenses
        WHERE strftime('%Y-%m', date) = ?
        """,
        (month,),
    )

    monthly_income = income_result["total"]
    monthly_expenses = expense_result["total"]

    upcoming_bills = fetch_all(
        """
        SELECT
            bill_name AS name,
            due_date,
            amount,
            CASE
                WHEN due_date < ? THEN 'Overdue'
                WHEN due_date <= date(?, '+3 days') THEN 'Due soon'
                ELSE 'Upcoming'
            END AS status
        FROM bills
        WHERE status = 'unpaid'
          AND due_date >= date('now', 'localtime')
        ORDER BY due_date ASC
        LIMIT 5
        """,
        (today.isoformat(), today.isoformat()),
    )

    recent_expenses = fetch_all(
        """
        SELECT
            date,
            title,
            category,
            amount,
            'Expense' AS type
        FROM expenses
        ORDER BY date DESC, id DESC
        LIMIT 5
        """
    )

    recent_income = fetch_all(
        """
        SELECT
            date,
            source AS title,
            'Income' AS category,
            amount,
            'Income' AS type
        FROM income
        ORDER BY date DESC, id DESC
        LIMIT 5
        """
    )

    transactions = sorted(
        recent_expenses + recent_income,
        key=lambda item: item["date"],
        reverse=True,
    )[:5]

    expense_breakdown = fetch_all(
        """
        SELECT category, SUM(amount) AS amount
        FROM expenses
        WHERE strftime('%Y-%m', date) = ?
        GROUP BY category
        ORDER BY amount DESC
        """,
        (month,),
    )

    return {
        "monthly_income": monthly_income,
        "monthly_expenses": monthly_expenses,
        "balance": monthly_income - monthly_expenses,
        "upcoming_bills": upcoming_bills,
        "recent_transactions": transactions,
        "expense_breakdown": expense_breakdown,
    }