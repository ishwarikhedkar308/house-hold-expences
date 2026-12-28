
"""Monthly financial report service."""

from database.db_connection import fetch_all, fetch_one


def get_monthly_report(year, month):
    """Return income, expenses, balance and category breakdown."""

    year = int(year)
    month = int(month)

    if not 1 <= month <= 12:
        raise ValueError("Month must be between 1 and 12.")

    month_key = f"{year:04d}-{month:02d}"

    income_result = fetch_one(
        """
        SELECT COALESCE(SUM(amount), 0) AS total
        FROM income
        WHERE strftime('%Y-%m', date) = ?
        """,
        (month_key,),
    )

    expense_result = fetch_one(
        """
        SELECT COALESCE(SUM(amount), 0) AS total
        FROM expenses
        WHERE strftime('%Y-%m', date) = ?
        """,
        (month_key,),
    )

    category_breakdown = fetch_all(
        """
        SELECT category, SUM(amount) AS amount
        FROM expenses
        WHERE strftime('%Y-%m', date) = ?
        GROUP BY category
        ORDER BY amount DESC
        """,
        (month_key,),
    )

    total_income = income_result["total"]
    total_expenses = expense_result["total"]

    return {
        "income": total_income,
        "expenses": total_expenses,
        "balance": total_income - total_expenses,
        "category_breakdown": category_breakdown,
    }
