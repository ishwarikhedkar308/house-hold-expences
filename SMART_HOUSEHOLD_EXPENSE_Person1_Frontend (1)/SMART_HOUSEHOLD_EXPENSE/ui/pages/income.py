from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QMessageBox
from ui.components.common import make_table, action_button, money
from ui import service_bridge as services
from ui.dialogs.add_income import AddIncomeDialog

class IncomePage(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self); self.layout.setContentsMargins(0,4,0,0); self.layout.setSpacing(16)
        self.refresh()
    def refresh(self):
        while self.layout.count():
            item=self.layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        top=QHBoxLayout(); labels=QVBoxLayout()
        title=QLabel("Income"); title.setObjectName("pageTitle")
        sub=QLabel("Keep an eye on money coming into your household."); sub.setObjectName("muted")
        labels.addWidget(title); labels.addWidget(sub); top.addLayout(labels); top.addStretch()
        add=action_button("+  Add income"); add.clicked.connect(self.add_record); top.addWidget(add)
        self.layout.addLayout(top)
        panel=QFrame(); panel.setObjectName("panel"); pl=QVBoxLayout(panel)
        rows=services.list_income()
        table_rows=[]
        for x in rows:
            vals=[]
            for field in ['date', 'description', 'category', 'amount']:
                value=x.get(field, "")
                if field in ("amount","limit","spent","remaining"): value=money(value)
                vals.append(value)
            if "income" == "budgets":
                vals.append(money(max(0, float(x.get("limit",0))-float(x.get("spent",0)))))
            table_rows.append(vals)
        pl.addWidget(make_table(['Date', 'Source', 'Category', 'Amount'], table_rows))
        self.layout.addWidget(panel); self.layout.addStretch()
    def add_record(self):
        dialog=AddIncomeDialog(self)
        if dialog.exec():
            payload=dialog.get_data()
            ok=services.create_income(payload)
            if ok: self.refresh()
            else: QMessageBox.warning(self, "Unable to save", "The service could not save this record.")
