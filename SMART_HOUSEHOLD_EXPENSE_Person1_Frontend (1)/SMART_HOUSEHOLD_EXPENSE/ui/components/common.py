from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem, QHeaderView
from PySide6.QtCore import Qt
from config import CURRENCY_SYMBOL

def money(value):
    try:
        return f"{CURRENCY_SYMBOL}{float(value):,.2f}"
    except (TypeError, ValueError):
        return f"{CURRENCY_SYMBOL}0.00"

def section_title(title, subtitle=None):
    wrap = QVBoxLayout()
    heading = QLabel(title); heading.setObjectName("pageTitle")
    wrap.addWidget(heading)
    if subtitle:
        sub = QLabel(subtitle); sub.setObjectName("muted")
        wrap.addWidget(sub)
    return wrap

def make_card(title, value, hint="", accent="blue"):
    card = QFrame(); card.setObjectName("summaryCard")
    layout = QVBoxLayout(card); layout.setContentsMargins(20, 18, 20, 18); layout.setSpacing(8)
    t = QLabel(title); t.setObjectName("cardLabel")
    v = QLabel(value); v.setObjectName("cardValue"); v.setProperty("accent", accent)
    h = QLabel(hint); h.setObjectName("muted")
    layout.addWidget(t); layout.addWidget(v); layout.addWidget(h)
    return card

def make_table(headers, rows, empty_text="No records found"):
    table = QTableWidget()
    table.setColumnCount(len(headers)); table.setHorizontalHeaderLabels(headers)
    table.setRowCount(len(rows)); table.setAlternatingRowColors(True)
    table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
    table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
    table.verticalHeader().setVisible(False)
    table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
    table.setMinimumHeight(230)
    for r, row in enumerate(rows):
        for c, value in enumerate(row):
            item = QTableWidgetItem(str(value))
            if c == len(headers)-1: item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignRight)
            table.setItem(r, c, item)
    if not rows:
        table.setRowCount(1)
        item = QTableWidgetItem(empty_text); item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        table.setItem(0, 0, item); table.setSpan(0, 0, 1, len(headers))
    return table

def action_button(text, primary=True):
    b = QPushButton(text); b.setObjectName("primaryButton" if primary else "secondaryButton")
    b.setCursor(Qt.CursorShape.PointingHandCursor)
    return b
