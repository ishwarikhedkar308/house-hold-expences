from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel, QFrame
from ui.components.common import make_card, make_table, money
from ui.components.charts import ExpenseChart
from ui import service_bridge as services

class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self); self.layout.setContentsMargins(0, 4, 0, 0); self.layout.setSpacing(18)
        self.refresh()
    def refresh(self):
        while self.layout.count():
            item = self.layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        data = services.summary()
        cards = QGridLayout(); cards.setSpacing(14)
        cards.addWidget(make_card("MONTHLY INCOME", money(data.get("monthly_income")), "Income received this month", "green"), 0, 0)
        cards.addWidget(make_card("MONTHLY EXPENSES", money(data.get("monthly_expenses")), "Spending this month", "red"), 0, 1)
        cards.addWidget(make_card("REMAINING BALANCE", money(data.get("balance")), "Income less expenses", "blue"), 0, 2)
        self.layout.addLayout(cards)
        mid = QHBoxLayout(); mid.setSpacing(16)
        chart_frame = QFrame(); chart_frame.setObjectName("panel")
        cl = QVBoxLayout(chart_frame); title = QLabel("Expense breakdown"); title.setObjectName("panelTitle")
        cl.addWidget(title); cl.addWidget(ExpenseChart(data.get("expense_breakdown", {})))
        bills_frame = QFrame(); bills_frame.setObjectName("panel")
        bl = QVBoxLayout(bills_frame); bt = QLabel("Upcoming bills"); bt.setObjectName("panelTitle"); bl.addWidget(bt)
        bills = data.get("upcoming_bills", [])
        bl.addWidget(make_table(["Bill", "Due date", "Amount"], [[b.get("name",""), b.get("due_date",""), money(b.get("amount",0))] for b in bills]))
        mid.addWidget(chart_frame, 1); mid.addWidget(bills_frame, 1); self.layout.addLayout(mid)
        recent = QFrame(); recent.setObjectName("panel"); rl = QVBoxLayout(recent)
        title = QLabel("Recent transactions"); title.setObjectName("panelTitle"); rl.addWidget(title)
        tx = data.get("recent_transactions", [])
        rl.addWidget(make_table(["Date", "Description", "Category", "Type", "Amount"],
            [[x.get("date",""), x.get("description",""), x.get("category",""), x.get("type",""), money(x.get("amount",0))] for x in tx]))
        self.layout.addWidget(recent)
