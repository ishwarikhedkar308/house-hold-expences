
from services.bill_service import BillService
from datetime import date, timedelta


class FakeBillRepository:

    def __init__(self):
        self.bills = {}
        self.next_id = 1

    def add_bill(self, data):
        bill = dict(data)
        bill["id"] = self.next_id
        self.bills[self.next_id] = bill
        self.next_id += 1
        return bill["id"]

    def get_bill_by_id(self, bill_id):
        return self.bills.get(bill_id)

    def get_all_bills(self):
        return list(self.bills.values())

    def update_bill(self, bill_id, data):
        self.bills[bill_id].update(data)
        return True

    def delete_bill(self, bill_id):
        del self.bills[bill_id]
        return True

    def search_bills(self, keyword):
        return [
            b for b in self.bills.values()
            if keyword.lower() in b["bill_name"].lower()
        ]

    def mark_bill_paid(self, bill_id, payment_date):
        self.bills[bill_id]["status"] = "paid"
        self.bills[bill_id]["paid_at"] = payment_date
        return True


def test_add_bill():

    repo = FakeBillRepository()
    service = BillService(repo)

    bill = {
        "bill_name": "Electricity",
        "amount": 1500,
        "due_date": (
            date.today() + timedelta(days=3)
        ).isoformat(),
        "category": "Electricity",
        "status": "unpaid",
        "recurring_frequency": "monthly"
    }

    bill_id = service.add_bill(bill)

    assert bill_id == 1
    assert len(service.get_all_bills()) == 1


def test_mark_bill_paid():

    repo = FakeBillRepository()
    service = BillService(repo)

    bill = {
        "bill_name": "Internet",
        "amount": 800,
        "due_date": date.today().isoformat(),
        "category": "Internet",
        "status": "unpaid",
        "recurring_frequency": "monthly"
    }

    bill_id = service.add_bill(bill)

    service.mark_bill_paid(bill_id)

    assert (
        repo.get_bill_by_id(bill_id)["status"]
        == "paid"
    )
