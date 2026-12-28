from pathlib import Path

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QFrame
)
from PySide6.QtCore import Signal, Qt
from PySide6.QtGui import QPixmap


class Sidebar(QWidget):
    page_selected = Signal(str)

    ITEMS = [
        ("⌂", "Dashboard", "dashboard"),
        ("↘", "Expenses", "expenses"),
        ("↗", "Income", "income"),
        ("▣", "Bills", "bills"),
        ("◉", "Budgets", "budgets"),
        ("▤", "Reports", "reports"),
        ("⚙", "Settings", "settings"),
    ]

    def __init__(self):
        super().__init__()
        self.setObjectName("sidebar")
        self.setFixedWidth(225)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 20, 15, 18)
        layout.setSpacing(7)

        # Actual SHF image logo
        brand_row = QHBoxLayout()
        brand_row.setSpacing(10)

        logo_label = QLabel()
        logo_label.setFixedSize(54, 54)
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        project_root = Path(__file__).resolve().parents[2]
        logo_path = project_root / "assets" / "images" / "shf_logo.png"

        pixmap = QPixmap(str(logo_path))
        if not pixmap.isNull():
            logo_label.setPixmap(
                pixmap.scaled(
                    54, 54,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
            )
        else:
            logo_label.setText("SHF")
            logo_label.setObjectName("logoFallback")

        brand_text = QVBoxLayout()
        brand_name = QLabel("SHF")
        brand_name.setObjectName("brand")
        brand_subtitle = QLabel("FINANCE")
        brand_subtitle.setObjectName("sidebarCaption")
        brand_text.addWidget(brand_name)
        brand_text.addWidget(brand_subtitle)

        brand_row.addWidget(logo_label)
        brand_row.addLayout(brand_text)
        brand_row.addStretch()
        layout.addLayout(brand_row)

        layout.addSpacing(28)

        section = QLabel("MAIN MENU")
        section.setObjectName("sidebarCaption")
        layout.addWidget(section)
        layout.addSpacing(5)

        self.buttons = {}

        for icon, label, key in self.ITEMS:
            button = QPushButton(f"{icon}    {label}")
            button.setObjectName("navButton")
            button.setCheckable(True)
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setMinimumHeight(43)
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

        footer_title = QLabel("MANAGE SMARTER")
        footer_title.setObjectName("sidebarFooterTitle")
        layout.addWidget(footer_title)

        footer = QLabel("Your household finances, in one place.")
        footer.setObjectName("sidebarFoot")
        footer.setWordWrap(True)
        layout.addWidget(footer)

        self.set_active("dashboard")

    def set_active(self, key):
        for name, button in self.buttons.items():
            button.setChecked(name == key)
