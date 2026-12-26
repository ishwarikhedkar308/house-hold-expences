from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame, QGridLayout
from ui.components.common import make_card, make_table, money
from ui.components.charts import ExpenseChart
from ui import service_bridge as services

class ReportsPage(QWidget):
    def __init__(self):
        super().__init__(); layout=QVBoxLayout(self); layout.setContentsMargins(0,4,0,0); layout.setSpacing(16)
        title=QLabel("Reports & insights"); title.setObjectName("pageTitle")
        sub=QLabel("Understand your household's income and spending patterns."); sub.setObjectName("muted")
        layout.addWidget(title); layout.addWidget(sub)
        data=services.summary()
        cards=QGridLayout(); cards.addWidget(make_card("TOTAL INCOME",money(data.get("monthly_income")),"Current month","green"),0,0)
        cards.addWidget(make_card("TOTAL EXPENSES",money(data.get("monthly_expenses")),"Current month","red"),0,1)
        cards.addWidget(make_card("NET BALANCE",money(data.get("balance")),"Current month","blue"),0,2); layout.addLayout(cards)
        panel=QFrame(); panel.setObjectName("panel"); pl=QVBoxLayout(panel)
        heading=QLabel("Spending by category"); heading.setObjectName("panelTitle"); pl.addWidget(heading)
        pl.addWidget(ExpenseChart(data.get("expense_breakdown",{}))); layout.addWidget(panel); layout.addStretch()
