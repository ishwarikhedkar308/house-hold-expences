from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QTableWidget, QTableWidgetItem, QHeaderView,
    QLabel, QProgressBar, QMessageBox
)

from ui.components.common import PageTitle, Panel, money
from ui.components.summary_cards import SummaryCards
from ui.components.charts import ExpenseChart
from ui.service_gateway import dashboard_summary, list_records


class DashboardPage(QWidget):

    def __init__(self, parent=None):
        super().__init__()

        self.root = QVBoxLayout(self)
        self.root.setContentsMargins(22, 18, 22, 20)
        self.root.setSpacing(12)

        self.root.addWidget(
            PageTitle(
                "Dashboard",
                "Your household financial overview."
            )
        )

        self.cards = SummaryCards({})
        self.root.addWidget(self.cards)

        grid = QGridLayout()
        grid.setHorizontalSpacing(12)
        grid.setVerticalSpacing(12)

        # Compact expense chart
        chart_panel = Panel("Expense breakdown")
        self.chart = ExpenseChart()
        self.chart.setFixedHeight(205)
        chart_panel.layout_box.addWidget(self.chart)
        grid.addWidget(chart_panel, 0, 0)

        # Budget progress panel
        budget_panel = Panel("Budget overview")
        self.budget_content = QVBoxLayout()
        self.budget_content.setSpacing(10)
        budget_panel.layout_box.addLayout(self.budget_content)
        grid.addWidget(budget_panel, 0, 1)

        # Upcoming bills
        bills_panel = Panel("Upcoming bills")
        self.bills = self._table(
            ["Bill", "Due date", "Amount", "Status"]
        )
        bills_panel.layout_box.addWidget(self.bills)
        grid.addWidget(bills_panel, 1, 0)

        # Recent transactions
        recent_panel = Panel("Recent transactions")
        self.recent = self._table(
            ["Date", "Description", "Category", "Amount", "Type"]
        )
        recent_panel.layout_box.addWidget(self.recent)
        grid.addWidget(recent_panel, 1, 1)

        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 1)
        grid.setRowStretch(0, 1)
        grid.setRowStretch(1, 1)

        self.root.addLayout(grid, 1)

        self.refresh()

    def _table(self, headers):
        table = QTableWidget(0, len(headers))
        table.setHorizontalHeaderLabels(headers)

        table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        table.verticalHeader().hide()
        table.setAlternatingRowColors(True)
        table.setMinimumHeight(150)
        table.setMaximumHeight(205)

        return table

    def _show_budgets(self, budgets):

        while self.budget_content.count():
            item = self.budget_content.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        if not budgets:
            message = QLabel("No budgets created yet.")
            message.setObjectName("muted")
            message.setWordWrap(True)
            self.budget_content.addWidget(message)
            self.budget_content.addStretch()
            return

        for budget in budgets[:5]:

            name = (
                budget.get("category")
                or budget.get("name")
                or "Household budget"
            )

            limit = float(budget.get("limit", 0) or 0)
            spent = float(budget.get("spent", 0) or 0)

            row = QVBoxLayout()
            row.setSpacing(4)

            heading = QHBoxLayout()

            name_label = QLabel(str(name))
            name_label.setObjectName("cardLabel")

            amount_label = QLabel(
                f"{money(spent)} / {money(limit)}"
            )
            amount_label.setObjectName("muted")

            heading.addWidget(name_label)
            heading.addStretch()
            heading.addWidget(amount_label)

            progress = QProgressBar()
            progress.setObjectName("budgetProgress")
            progress.setTextVisible(False)
            progress.setFixedHeight(9)
            progress.setRange(0, 100)

            percentage = (
                int((spent / limit) * 100)
                if limit > 0 else 0
            )

            progress.setValue(max(0, min(percentage, 100)))

            if limit > 0 and spent > limit:
                progress.setStyleSheet(
                    "QProgressBar::chunk {"
                    "background-color: #FF788C;"
                    "border-radius: 4px;}"
                )
            else:
                progress.setStyleSheet(
                    "QProgressBar::chunk {"
                    "background-color: #4DB1FF;"
                    "border-radius: 4px;}"
                )

            status = QLabel(
                f"{percentage}% used"
                if limit > 0 else "No budget limit set"
            )
            status.setObjectName("muted")

            row.addLayout(heading)
            row.addWidget(progress)
            row.addWidget(status)

            container = QWidget()
            container.setLayout(row)
            self.budget_content.addWidget(container)

        self.budget_content.addStretch()

    def refresh(self):

        try:
            data = dashboard_summary()

            old = self.root.itemAt(1).widget()
            self.root.removeWidget(old)
            old.deleteLater()

            self.cards = SummaryCards(data)
            self.root.insertWidget(1, self.cards)

            self.chart.update_data(
                data.get("expense_breakdown", [])
            )

            budgets = list_records("budgets")
            self._show_budgets(budgets)

            for table, rows, keys in [
                (
                    self.bills,
                    data.get("upcoming_bills", []),
                    ("name", "due_date", "amount", "status")
                ),
                (
                    self.recent,
                    data.get("recent_transactions", []),
                    ("date", "title", "category", "amount", "type")
                )
            ]:

                table.setRowCount(len(rows))

                for r, item in enumerate(rows):
                    for c, key in enumerate(keys):

                        value = item.get(key, "")

                        if key == "amount":
                            value = money(value)

                        table.setItem(
                            r, c,
                            QTableWidgetItem(str(value))
                        )

        except Exception as exc:
            QMessageBox.critical(
                self,
                "Dashboard error",
                str(exc)
            )
