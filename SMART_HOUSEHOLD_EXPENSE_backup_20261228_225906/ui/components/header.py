
from PySide6.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QLineEdit,
)
from PySide6.QtCore import QDate, Qt


class Header(QWidget):
    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 20)
        layout.setSpacing(18)

        # Left side
        left = QVBoxLayout()
        left.setSpacing(5)

        self.eyebrow = QLabel("NEBULA  /  HOUSEHOLD FINANCE")
        self.eyebrow.setObjectName("eyebrow")

        self.date_label = QLabel(
            QDate.currentDate().toString("dddd, dd MMMM yyyy")
        )
        self.date_label.setObjectName("muted")

        left.addWidget(self.eyebrow)
        left.addWidget(self.date_label)

        layout.addLayout(left)
        layout.addStretch()

        # Search
        self.search = QLineEdit()
        self.search.setObjectName("headerSearch")
        self.search.setPlaceholderText("Search transactions...")
        self.search.setClearButtonEnabled(True)
        self.search.setFixedWidth(260)
        self.search.setMinimumHeight(40)

        layout.addWidget(self.search)

        # Profile indicator
        profile = QVBoxLayout()
        profile.setSpacing(2)

        avatar = QLabel("H")
        avatar.setObjectName("avatar")
        avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        avatar.setFixedSize(40, 40)

        profile.addWidget(avatar)
        layout.addLayout(profile)

