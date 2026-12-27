from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QLineEdit
)
from PySide6.QtCore import QDate

class Header(QWidget):
    def __init__(self):
        super().__init__()
        layout = QHBoxLayout(self); layout.setContentsMargins(0, 0, 0, 12)
        left = QVBoxLayout()
        self.eyebrow = QLabel("HOUSEHOLD OVERVIEW"); self.eyebrow.setObjectName("eyebrow")
        self.date_label = QLabel(QDate.currentDate().toString("dddd, dd MMMM yyyy")); self.date_label.setObjectName("muted")
        left.addWidget(self.eyebrow); left.addWidget(self.date_label)
        layout.addLayout(left); layout.addStretch()
        self.search = QLineEdit(); self.search.setPlaceholderText("Search transactions…"); self.search.setMaximumWidth(250)
        layout.addWidget(self.search)
        avatar = QLabel("U"); avatar.setObjectName("avatar"); layout.addWidget(avatar)
