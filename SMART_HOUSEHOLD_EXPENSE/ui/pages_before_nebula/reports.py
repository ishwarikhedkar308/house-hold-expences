from PySide6.QtWidgets import QWidget,QVBoxLayout,QHBoxLayout,QLabel,QSpinBox,QPushButton,QMessageBox
from PySide6.QtCore import QDate
from ui.components.common import PageTitle,Panel,money
from ui.components.charts import ExpenseChart
from ui.service_gateway import monthly_report
class ReportsPage(QWidget):
    def __init__(self,parent=None):
        super().__init__(); root=QVBoxLayout(self); root.setContentsMargins(28,24,28,28)
        root.addWidget(PageTitle("Reports","Review monthly income, expenses and category trends."))
        row=QHBoxLayout(); self.year=QSpinBox(); self.year.setRange(2000,2100); self.year.setValue(QDate.currentDate().year())
        self.month=QSpinBox(); self.month.setRange(1,12); self.month.setValue(QDate.currentDate().month())
        b=QPushButton("Generate report"); b.setObjectName("primaryButton"); b.clicked.connect(self.refresh)
        row.addWidget(QLabel("Year")); row.addWidget(self.year); row.addWidget(QLabel("Month")); row.addWidget(self.month); row.addWidget(b); row.addStretch(); root.addLayout(row)
        p=Panel("Monthly summary"); self.summary=QLabel("Choose a month and generate a report."); p.layout_box.addWidget(self.summary); root.addWidget(p)
        cp=Panel("Spending by category"); self.chart=ExpenseChart(); cp.layout_box.addWidget(self.chart); root.addWidget(cp,1)
    def refresh(self):
        try:
            d=monthly_report(self.year.value(),self.month.value())
            self.summary.setText(f"Income  {money(d.get('income'))}    •    Expenses  {money(d.get('expenses'))}    •    Balance  {money(d.get('balance'))}")
            self.chart.update_data(d.get("category_breakdown",[]))
        except Exception as e: QMessageBox.critical(self,"Report error",str(e))
