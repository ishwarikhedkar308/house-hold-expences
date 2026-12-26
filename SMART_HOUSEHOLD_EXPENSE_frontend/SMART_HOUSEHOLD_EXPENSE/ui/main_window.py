from PySide6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QStackedWidget, QLabel, QScrollArea
from PySide6.QtCore import Qt
from config import APP_NAME, WINDOW_MIN_WIDTH, WINDOW_MIN_HEIGHT
from ui.components.sidebar import Sidebar
from ui.components.header import Header
from ui.pages.dashboard import DashboardPage
from ui.pages.expenses import ExpensesPage
from ui.pages.income import IncomePage
from ui.pages.bills import BillsPage
from ui.pages.budgets import BudgetsPage
from ui.pages.reports import ReportsPage
from ui.pages.settings import SettingsPage

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__(); self.setWindowTitle(APP_NAME); self.setMinimumSize(WINDOW_MIN_WIDTH,WINDOW_MIN_HEIGHT); self.resize(1440,900)
        root=QWidget(); root.setObjectName("root"); self.setCentralWidget(root)
        outer=QHBoxLayout(root); outer.setContentsMargins(0,0,0,0); outer.setSpacing(0)
        self.sidebar=Sidebar(); outer.addWidget(self.sidebar)
        content=QWidget(); content.setObjectName("contentArea")
        col=QVBoxLayout(content); col.setContentsMargins(30,24,30,24); col.setSpacing(12)
        self.header=Header(); col.addWidget(self.header)
        self.stack=QStackedWidget(); col.addWidget(self.stack,1)
        self.pages={
            "dashboard":DashboardPage(), "expenses":ExpensesPage(), "income":IncomePage(),
            "bills":BillsPage(), "budgets":BudgetsPage(), "reports":ReportsPage(), "settings":SettingsPage()
        }
        self.keys=list(self.pages.keys())
        for page in self.pages.values():
            scroll=QScrollArea(); scroll.setWidgetResizable(True); scroll.setFrameShape(QScrollArea.Shape.NoFrame); scroll.setWidget(page); self.stack.addWidget(scroll)
        outer.addWidget(content,1)
        self.sidebar.page_selected.connect(self.navigate)
        self.navigate("dashboard")
    def navigate(self,key):
        if key not in self.pages: return
        self.stack.setCurrentIndex(self.keys.index(key)); self.sidebar.set_active(key)
        titles={"dashboard":"HOUSEHOLD OVERVIEW","expenses":"EXPENSE MANAGEMENT","income":"INCOME MANAGEMENT","bills":"PAYMENT TRACKER","budgets":"BUDGET PLANNING","reports":"FINANCIAL INSIGHTS","settings":"PREFERENCES"}
        self.header.eyebrow.setText(titles.get(key,"HOUSEHOLD"))
        page=self.pages[key]
        if hasattr(page,"refresh"): page.refresh()
