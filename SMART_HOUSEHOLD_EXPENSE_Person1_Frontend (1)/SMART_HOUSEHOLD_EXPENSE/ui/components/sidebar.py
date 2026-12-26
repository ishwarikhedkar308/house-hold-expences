from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QFrame, QSizePolicy
from PySide6.QtCore import Signal, Qt

class Sidebar(QWidget):
    page_selected = Signal(str)
    ITEMS = [
        ("⌂", "Dashboard", "dashboard"), ("↘", "Expenses", "expenses"),
        ("↗", "Income", "income"), ("▣", "Bills & reminders", "bills"),
        ("◫", "Budgets", "budgets"), ("▥", "Reports", "reports"),
        ("⚙", "Settings", "settings")
    ]
    def __init__(self):
        super().__init__()
        self.setObjectName("sidebar"); self.setFixedWidth(238)
        layout = QVBoxLayout(self); layout.setContentsMargins(17, 25, 17, 20); layout.setSpacing(8)
        brand = QLabel("◈  SMART HOUSEHOLD"); brand.setObjectName("brand")
        tagline = QLabel("PERSONAL FINANCE"); tagline.setObjectName("sidebarCaption")
        layout.addWidget(brand); layout.addWidget(tagline); layout.addSpacing(28)
        nav = QLabel("WORKSPACE"); nav.setObjectName("sidebarCaption"); layout.addWidget(nav)
        self.buttons = {}
        for icon, label, key in self.ITEMS:
            b = QPushButton(f"  {icon}     {label}")
            b.setObjectName("navButton"); b.setCheckable(True); b.setCursor(Qt.CursorShape.PointingHandCursor)
            b.clicked.connect(lambda checked=False, k=key: self.page_selected.emit(k))
            layout.addWidget(b); self.buttons[key] = b
        layout.addStretch()
        line = QFrame(); line.setObjectName("sidebarLine"); line.setFrameShape(QFrame.Shape.HLine); layout.addWidget(line)
        foot = QLabel("Household finances,\nmade simpler."); foot.setObjectName("sidebarFoot"); layout.addWidget(foot)
        self.set_active("dashboard")
    def set_active(self, key):
        for name, button in self.buttons.items(): button.setChecked(name == key)
