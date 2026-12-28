from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QMessageBox,
    QPushButton,
)
from PySide6.QtCore import Qt

from ui.components.common import PageTitle, money
from ui.service_gateway import list_records, add_record, delete_record
from ui.dialogs.record_dialog import RecordDialog


class RecordsPage(QWidget):
    def __init__(self, kind, title, subtitle, columns, parent=None):
        super().__init__()

        self.kind = kind
        self.columns = columns

        self.root = QVBoxLayout(self)
        self.root.setContentsMargins(28, 24, 28, 28)
        self.root.setSpacing(16)

        self.root.addWidget(PageTitle(title, subtitle))

        # Action buttons
        action_row = QHBoxLayout()
        action_row.addStretch()

        self.add_button = QPushButton("+ Add new")
        self.add_button.setObjectName("primaryButton")
        self.add_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.add_button.clicked.connect(self.add_item)
        action_row.addWidget(self.add_button)

        self.delete_button = None

        if self.kind == "expenses":
            self.delete_button = QPushButton("Delete selected")
            self.delete_button.setObjectName("secondaryButton")
            self.delete_button.setCursor(Qt.CursorShape.PointingHandCursor)
            self.delete_button.setEnabled(False)
            self.delete_button.clicked.connect(self.delete_item)
            action_row.addWidget(self.delete_button)

        self.root.addLayout(action_row)

        # Records table
        self.table = QTableWidget()
        self.table.setColumnCount(len(columns))
        self.table.setHorizontalHeaderLabels(
            [column[1] for column in columns]
        )

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.table.verticalHeader().hide()
        self.table.setAlternatingRowColors(True)
        self.table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )
        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )
        self.table.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )

        self.table.itemSelectionChanged.connect(
            self._update_delete_button
        )

        self.root.addWidget(self.table, 1)

        self.refresh()

    def refresh(self):
        try:
            rows = list_records(self.kind)

            self.table.setRowCount(len(rows))

            for row_index, item in enumerate(rows):
                for column_index, (field, _) in enumerate(self.columns):
                    value = item.get(field, "")

                    if field in ("amount", "limit", "spent"):
                        value = money(value)

                    cell = QTableWidgetItem(str(value))

                    # Preserve the real database ID in the first column.
                    if column_index == 0:
                        cell.setData(
                            Qt.ItemDataRole.UserRole,
                            item.get("id"),
                        )

                    self.table.setItem(row_index, column_index, cell)

            self._update_delete_button()

        except Exception as exc:
            QMessageBox.critical(
                self,
                "Unable to load records",
                str(exc),
            )

    def _update_delete_button(self):
        if self.delete_button is not None:
            self.delete_button.setEnabled(
                self.table.currentRow() >= 0
            )

    def add_item(self):
        dialog = RecordDialog(self.kind, self)

        if dialog.exec():
            try:
                add_record(self.kind, dialog.payload())
                self.refresh()

            except Exception as exc:
                QMessageBox.critical(
                    self,
                    "Unable to save",
                    str(exc),
                )

    def delete_item(self):
        if self.kind != "expenses":
            return

        row = self.table.currentRow()

        if row < 0:
            QMessageBox.information(
                self,
                "Select an expense",
                "Please select an expense before deleting.",
            )
            return

        first_cell = self.table.item(row, 0)

        if first_cell is None:
            QMessageBox.warning(
                self,
                "Unable to delete",
                "The selected expense could not be identified.",
            )
            return

        expense_id = first_cell.data(Qt.ItemDataRole.UserRole)

        if expense_id is None:
            QMessageBox.warning(
                self,
                "Unable to delete",
                "The database ID for this expense is missing. Refresh the page and try again.",
            )
            return

        description = self.table.item(row, 1)
        expense_name = description.text() if description else "this expense"

        answer = QMessageBox.question(
            self,
            "Confirm deletion",
            f"Are you sure you want to delete '{expense_name}'?\n\nThis action cannot be undone.",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        try:
            delete_record("expenses", expense_id)
            self.refresh()

            QMessageBox.information(
                self,
                "Expense deleted",
                "The selected expense was deleted successfully.",
            )

        except Exception as exc:
            QMessageBox.critical(
                self,
                "Unable to delete expense",
                str(exc),
            )
