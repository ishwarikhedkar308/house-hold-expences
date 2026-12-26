from PySide6.QtWidgets import QWidget,QVBoxLayout,QFormLayout,QLineEdit,QSpinBox,QPushButton,QMessageBox
from ui.components.common import PageTitle,Panel
from ui.service_gateway import get_settings,save_settings
class SettingsPage(QWidget):
    def __init__(self,parent=None):
        super().__init__(); root=QVBoxLayout(self); root.setContentsMargins(28,24,28,28)
        root.addWidget(PageTitle("Settings","Personalise your household workspace and reminders."))
        p=Panel("Household preferences"); form=QFormLayout(); self.name=QLineEdit()
        self.budget=QSpinBox(); self.budget.setRange(0,99999999); self.budget.setPrefix("₹ ")
        self.days=QSpinBox(); self.days.setRange(0,30); self.days.setSuffix(" days before due date")
        form.addRow("Household name",self.name); form.addRow("Monthly budget",self.budget); form.addRow("Bill reminder",self.days); p.layout_box.addLayout(form)
        b=QPushButton("Save settings"); b.setObjectName("primaryButton"); b.clicked.connect(self.save); p.layout_box.addWidget(b); root.addWidget(p); root.addStretch(); self.load()
    def load(self):
        d=get_settings(); self.name.setText(str(d.get("household_name",""))); self.budget.setValue(int(d.get("monthly_budget",0))); self.days.setValue(int(d.get("reminder_days",3)))
    def save(self):
        try:
            save_settings({"household_name":self.name.text().strip(),"monthly_budget":self.budget.value(),"reminder_days":self.days.value()})
            QMessageBox.information(self,"Saved","Your preferences have been saved.")
        except Exception as e: QMessageBox.critical(self,"Save failed",str(e))
