from PySide6.QtWidgets import QFrame,QHBoxLayout,QLabel
from PySide6.QtCore import QDate
class Header(QFrame):
    def __init__(self):
        super().__init__(); row=QHBoxLayout(self); row.setContentsMargins(0,0,0,18)
        label=QLabel("Good day! Here's your household overview."); label.setObjectName("headerWelcome"); row.addWidget(label); row.addStretch()
        date=QLabel(QDate.currentDate().toString("dddd, d MMMM yyyy")); date.setObjectName("muted"); row.addWidget(date)
