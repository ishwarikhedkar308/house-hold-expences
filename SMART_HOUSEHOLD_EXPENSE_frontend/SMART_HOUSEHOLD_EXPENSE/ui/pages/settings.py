from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QCheckBox, QComboBox, QPushButton, QFrame, QMessageBox, QFormLayout
from ui import service_bridge as services

class SettingsPage(QWidget):
    def __init__(self):
        super().__init__(); self.layout=QVBoxLayout(self); self.layout.setContentsMargins(0,4,0,0); self.layout.setSpacing(16)
        title=QLabel("Settings"); title.setObjectName("pageTitle"); self.layout.addWidget(title)
        sub=QLabel("Manage preferences for your household finance workspace."); sub.setObjectName("muted"); self.layout.addWidget(sub)
        panel=QFrame(); panel.setObjectName("panel"); form=QFormLayout(panel); form.setContentsMargins(24,24,24,24); form.setSpacing(18)
        settings=services.get_settings()
        self.currency=QComboBox(); self.currency.addItem("Indian Rupee (₹)", "INR")
        self.reminders=QCheckBox("Enable bill reminders"); self.reminders.setChecked(settings.get("reminders",True))
        self.notifications=QCheckBox("Enable desktop notifications"); self.notifications.setChecked(settings.get("notifications",True))
        form.addRow("Display currency",self.currency); form.addRow("",self.reminders); form.addRow("",self.notifications)
        self.layout.addWidget(panel); save=QPushButton("Save preferences"); save.setObjectName("primaryButton"); save.clicked.connect(self.save); self.layout.addWidget(save); self.layout.addStretch()
    def save(self):
        payload={"currency":self.currency.currentData(),"reminders":self.reminders.isChecked(),"notifications":self.notifications.isChecked()}
        if services.save_settings(payload): QMessageBox.information(self,"Settings","Preferences saved.")
