from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QMessageBox
from ui.components.common import make_table, action_button, money
from ui import service_bridge as services
from ui.dialogs.add_bill import AddBillDialog

class BillsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self); self.layout.setContentsMargins(0,4,0,0); self.layout.setSpacing(16)
        self.refresh()
    def refresh(self):
        while self.layout.count():
            item=self.layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        top=QHBoxLayout(); labels=QVBoxLayout()
        title=QLabel("Bills & reminders"); title.setObjectName("pageTitle")
        sub=QLabel("Stay ahead of recurring payments and due dates."); sub.setObjectName("muted")
        labels.addWidget(title); labels.addWidget(sub); top.addLayout(labels); top.addStretch()
        add=action_button("+  Add bill"); add.clicked.connect(self.add_record); top.addWidget(add)
        self.layout.addLayout(top)
        panel=QFrame(); panel.setObjectName("panel"); pl=QVBoxLayout(panel)
        rows=services.list_bills()
        table_rows=[]
        for x in rows:
            vals=[]
            for field in ['name', 'due_date', 'amount', 'status']:
                value=x.get(field, "")
                if field in ("amount","limit","spent","remaining"): value=money(value)
                vals.append(value)
            if "bills" == "budgets":
                vals.append(money(max(0, float(x.get("limit",0))-float(x.get("spent",0)))))
            table_rows.append(vals)
        pl.addWidget(make_table(['Bill', 'Due date', 'Amount', 'Status'], table_rows))
        self.layout.addWidget(panel); self.layout.addStretch()
    def add_record(self):
        dialog=AddBillDialog(self)
        if dialog.exec():
            payload=dialog.get_data()
            ok=services.create_bill(payload)
            if ok: self.refresh()
            else: QMessageBox.warning(self, "Unable to save", "The service could not save this record.")
