"""Business logic for household bill management."""

from datetime import date, datetime

from models.bill_model import BillRepository


class BillService:
    """Validates and manages household bills."""

    def __init__(self, repository=None):
        self.repository = repository or BillRepository()

    def add_bill(self, data):
        required = ("bill_name", "amount", "due_date", "category")

        for field in required:
            if field not in data or data[field] in (None, ""):
                raise ValueError(f"{field} is required.")

        try:
            amount = float(data["amount"])
        except (TypeError, ValueError):
            raise ValueError("Bill amount must be a valid number.")

        if amount <= 0:
            raise ValueError("Bill amount must be greater than zero.")

        try:
            datetime.strptime(data["due_date"], "%Y-%m-%d")
        except (TypeError, ValueError):
            raise ValueError("Due date must use YYYY-MM-DD format.")

        bill = dict(data)
        bill["bill_name"] = str(data["bill_name"]).strip()
        bill["category"] = str(data["category"]).strip()
        bill["amount"] = amount
        bill["status"] = str(data.get("status", "unpaid")).lower()
        bill["recurring_frequency"] = data.get(
            "recurring_frequency", "none"
        )

        if bill["status"] not in ("paid", "unpaid"):
            raise ValueError("Status must be 'paid' or 'unpaid'.")

        return self.repository.add_bill(bill)

    def get_all_bills(self):
        return self.repository.get_all_bills()

    def get_bill_by_id(self, bill_id):
        return self.repository.get_bill_by_id(bill_id)

    def update_bill(self, bill_id, data):
        if not self.repository.get_bill_by_id(bill_id):
            raise ValueError("Bill not found.")

        if "amount" in data and float(data["amount"]) <= 0:
            raise ValueError("Bill amount must be greater than zero.")

        return self.repository.update_bill(bill_id, data)

    def delete_bill(self, bill_id):
        if not self.repository.get_bill_by_id(bill_id):
            raise ValueError("Bill not found.")

        return self.repository.delete_bill(bill_id)

    def search_bills(self, keyword):
        return self.repository.search_bills(keyword)

    def mark_bill_paid(self, bill_id, payment_date=None):
        if not self.repository.get_bill_by_id(bill_id):
            raise ValueError("Bill not found.")

        payment_date = payment_date or date.today().isoformat()

        try:
            datetime.strptime(payment_date, "%Y-%m-%d")
        except (TypeError, ValueError):
            raise ValueError("Payment date must use YYYY-MM-DD format.")

        return self.repository.mark_bill_paid(bill_id, payment_date)


# Module-level functions used by ui/service_gateway.py

_default_service = BillService()


def add_bill(payload):
    payload = dict(payload)

    # Convert the UI field to the database/service field.
    if "name" in payload and "bill_name" not in payload:
        payload["bill_name"] = payload.pop("name")

    return _default_service.add_bill(payload)


def list_bills(filters=None):
    bills = _default_service.get_all_bills()

    # The UI expects "name"; the database stores "bill_name".
    for bill in bills:
        bill["name"] = bill["bill_name"]

    if filters:
        bills = [
            bill for bill in bills
            if all(
                str(bill.get(key, "")).lower() == str(value).lower()
                for key, value in filters.items()
            )
        ]

    return bills


def mark_bill_paid(bill_id, payment_date=None):
    return _default_service.mark_bill_paid(bill_id, payment_date)