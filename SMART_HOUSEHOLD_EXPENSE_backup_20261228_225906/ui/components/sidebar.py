
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton, QFrame
)
from PySide6.QtCore import Signal, Qt


class Sidebar(QWidget):
    page_selected = Signal(str)

    ITEMS = [
        ("◈", "Dashboard", "dashboard"),
        ("↘", "Expenses", "expenses"),
        ("↗", "Income", "income"),
        ("▣", "Bills & reminders", "bills"),
        ("◎", "Budgets", "budgets"),
        ("▤", "Reports", "reports"),
        ("⚙", "Settings", "settings"),
    ]

    def __init__(self):
        super().__init__()

        self.setObjectName("sidebar")
        self.setFixedWidth(250)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 26, 18, 22)
        layout.setSpacing(9)

        # NEBULA brand
        brand = QLabel("◈  NEBULA")
        brand.setObjectName("brand")
        layout.addWidget(brand)

        tagline = QLabel("SMART HOUSEHOLD FINANCE")
        tagline.setObjectName("sidebarCaption")
        layout.addWidget(tagline)

        layout.addSpacing(35)

        section = QLabel("WORKSPACE")
        section.setObjectName("sidebarCaption")
        layout.addWidget(section)
        layout.addSpacing(7)

        self.buttons = {}

        for icon, label, key in self.ITEMS:
            button = QPushButton(f"{icon}     {label}")
            button.setObjectName("navButton")
            button.setCheckable(True)
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setMinimumHeight(46)

            button.clicked.connect(
                lambda checked=False, page=key:
                self.page_selected.emit(page)
            )

            layout.addWidget(button)
            self.buttons[key] = button

        layout.addStretch()

        line = QFrame()
        line.setObjectName("sidebarLine")
        line.setFrameShape(QFrame.Shape.HLine)
        layout.addWidget(line)

        footer_title = QLabel("YOUR FINANCES.")
        footer_title.setObjectName("sidebarFooterTitle")
        layout.addWidget(footer_title)

        footer = QLabel("Clear insights.\nSmarter household decisions.")
        footer.setObjectName("sidebarFoot")
        footer.setWordWrap(True)
        layout.addWidget(footer)

        self.set_active("dashboard")

    def set_active(self, key):
        for name, button in self.buttons.items():
            button.setChecked(name == key)
