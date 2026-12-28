from PySide6.QtWidgets import QWidget,QVBoxLayout,QGridLayout,QTableWidget,QTableWidgetItem,QHeaderView
from ui.components.common import PageTitle,Panel,money
from ui.components.summary_cards import SummaryCards
from ui.components.charts import ExpenseChart
from ui.service_gateway import dashboard_summary

class DashboardPage(QWidget):
    def __init__(self,parent=None):
        super().__init__(); self.root=QVBoxLayout(self); self.root.setContentsMargins(28,24,28,28); self.root.setSpacing(16)
        self.root.addWidget(PageTitle("Dashboard","A clear picture of your household finances."))
        self.cards=SummaryCards({}); self.root.addWidget(self.cards)
        grid=QGridLayout(); grid.setSpacing(16)
        cp=Panel("Expense breakdown"); self.chart=ExpenseChart(); cp.layout_box.addWidget(self.chart); grid.addWidget(cp,0,0)
        bp=Panel("Upcoming bills"); self.bills=self._table(["Bill","Due date","Amount","Status"]); bp.layout_box.addWidget(self.bills); grid.addWidget(bp,0,1)
        rp=Panel("Recent transactions"); self.recent=self._table(["Date","Description","Category","Amount","Type"]); rp.layout_box.addWidget(self.recent); grid.addWidget(rp,1,0,1,2)
        self.root.addLayout(grid,1); self.refresh()
    def _table(self,headers):
        t=QTableWidget(0,len(headers)); t.setHorizontalHeaderLabels(headers); t.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        t.verticalHeader().hide(); t.setAlternatingRowColors(True); t.setMinimumHeight(145); return t
    def refresh(self):
        data=dashboard_summary()
        old=self.root.itemAt(1).widget(); self.root.removeWidget(old); old.deleteLater()
        self.cards=SummaryCards(data); self.root.insertWidget(1,self.cards); self.chart.update_data(data.get("expense_breakdown",[]))
        for table,rows,keys in [(self.bills,data.get("upcoming_bills",[]),("name","due_date","amount","status")),
                                (self.recent,data.get("recent_transactions",[]),("date","title","category","amount","type"))]:
            table.setRowCount(len(rows))
            for r,item in enumerate(rows):
                for c,key in enumerate(keys):
                    v=money(item.get(key)) if key=="amount" else item.get(key,"")
                    table.setItem(r,c,QTableWidgetItem(str(v)))
