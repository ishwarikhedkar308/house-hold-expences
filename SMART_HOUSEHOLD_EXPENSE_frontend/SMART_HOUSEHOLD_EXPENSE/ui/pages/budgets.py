from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QMessageBox
from ui.components.common import make_table, action_button, money
from ui import service_bridge as services
from ui.dialogs.add_budget import AddBudgetDialog

class BudgetsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self); self.layout.setContentsMargins(0,4,0,0); self.layout.setSpacing(16)
        self.refresh()
    def refresh(self):
        while self.layout.count():
            item=self.layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        top=QHBoxLayout(); labels=QVBoxLayout()
        title=QLabel("Budgets"); title.setObjectName("pageTitle")
        sub=QLabel("Set category limits and monitor your progress."); sub.setObjectName("muted")
        labels.addWidget(title); labels.addWidget(sub); top.addLayout(labels); top.addStretch()
        add=action_button("+  Add budget"); add.clicked.connect(self.add_record); top.addWidget(add)
        self.layout.addLayout(top)
        panel=QFrame(); panel.setObjectName("panel"); pl=QVBoxLayout(panel)
        rows=services.list_budgets()
        table_rows=[]
        for x in rows:
            vals=[]
            for field in ['category', 'limit', 'spent']:
                value=x.get(field, "")
                if field in ("amount","limit","spent","remaining"): value=money(value)
                vals.append(value)
            if "budgets" == "budgets":
                vals.append(money(max(0, float(x.get("limit",0))-float(x.get("spent",0)))))
            table_rows.append(vals)
        pl.addWidget(make_table(['Category', 'Budget limit', 'Spent', 'Remaining'], table_rows))
        self.layout.addWidget(panel); self.layout.addStretch()
    def add_record(self):
        dialog=AddBudgetDialog(self)
        if dialog.exec():
            payload=dialog.get_data()
            ok=services.create_budget(payload)
            if ok: self.refresh()
            else: QMessageBox.warning(self, "Unable to save", "The service could not save this record.")
