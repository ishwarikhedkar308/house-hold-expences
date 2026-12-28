from PySide6.QtWidgets import (
    QFrame, QLabel, QVBoxLayout, QHBoxLayout, QPushButton,
    QTableWidget, QTableWidgetItem, QHeaderView
)
from PySide6.QtCore import Qt
from config import CURRENCY_SYMBOL


def money(value):
    try:
        return f"{CURRENCY_SYMBOL}{float(value):,.2f}"
    except (TypeError, ValueError):
        return f"{CURRENCY_SYMBOL}0.00"


class PageTitle(QFrame):
    def __init__(self, title, subtitle="", action_text=None, action=None):
        super().__init__()
        row = QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 12)

        col = QVBoxLayout()
        heading = QLabel(title)
        heading.setObjectName("pageTitle")
        col.addWidget(heading)

        if subtitle:
            sub = QLabel(subtitle)
            sub.setObjectName("muted")
            col.addWidget(sub)

        row.addLayout(col)
        row.addStretch()

        if action_text:
            button = QPushButton(action_text)
            button.setObjectName("primaryButton")
            if action:
                button.clicked.connect(action)
            row.addWidget(button)


class Panel(QFrame):
    def __init__(self, title=None):
        super().__init__()
        self.setObjectName("panel")
        self.layout_box = QVBoxLayout(self)
        self.layout_box.setContentsMargins(18, 16, 18, 18)
        self.layout_box.setSpacing(12)

        if title:
            label = QLabel(title)
            label.setObjectName("panelTitle")
            self.layout_box.addWidget(label)


def section_title(title, subtitle=None):
    layout = QVBoxLayout()

    heading = QLabel(title)
    heading.setObjectName("pageTitle")
    layout.addWidget(heading)

    if subtitle:
        sub = QLabel(subtitle)
        sub.setObjectName("muted")
        layout.addWidget(sub)

    return layout


def make_card(title, value, hint="", accent="blue"):
    card = QFrame()
    card.setObjectName("summaryCard")

    layout = QVBoxLayout(card)
    layout.setContentsMargins(20, 18, 20, 18)
    layout.setSpacing(8)

    heading = QLabel(title)
    heading.setObjectName("cardLabel")

    amount = QLabel(str(value))
    amount.setObjectName("cardValue")
    amount.setProperty("accent", accent)

    description = QLabel(hint)
    description.setObjectName("muted")

    layout.addWidget(heading)
    layout.addWidget(amount)
    layout.addWidget(description)

    return card


def make_table(headers, rows, empty_text="No records found"):
    table = QTableWidget()
    table.setColumnCount(len(headers))
    table.setHorizontalHeaderLabels(headers)
    table.setRowCount(len(rows))
    table.setAlternatingRowColors(True)
    table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
    table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
    table.verticalHeader().setVisible(False)
    table.horizontalHeader().setSectionResizeMode(
        QHeaderView.ResizeMode.Stretch
    )
    table.setMinimumHeight(230)

    for row_index, row in enumerate(rows):
        for column_index, value in enumerate(row):
            item = QTableWidgetItem(str(value))

            if column_index == len(headers) - 1:
                item.setTextAlignment(
                    Qt.AlignmentFlag.AlignVCenter |
                    Qt.AlignmentFlag.AlignRight
                )

            table.setItem(row_index, column_index, item)

    if not rows and headers:
        table.setRowCount(1)
        item = QTableWidgetItem(empty_text)
        item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        table.setItem(0, 0, item)
        table.setSpan(0, 0, 1, len(headers))

    return table


def action_button(text, primary=True):
    button = QPushButton(text)
    button.setObjectName(
        "primaryButton" if primary else "secondaryButton"
    )
    button.setCursor(Qt.CursorShape.PointingHandCursor)
    return button
