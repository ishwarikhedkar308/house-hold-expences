from PySide6.QtWidgets import QMainWindow,QWidget,QHBoxLayout,QVBoxLayout,QStackedWidget,QMessageBox
from config import APP_NAME,DEFAULT_WINDOW_WIDTH,DEFAULT_WINDOW_HEIGHT,MIN_WINDOW_WIDTH,MIN_WINDOW_HEIGHT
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
        super().__init__(); self.setWindowTitle(APP_NAME); self.resize(DEFAULT_WINDOW_WIDTH,DEFAULT_WINDOW_HEIGHT); self.setMinimumSize(MIN_WINDOW_WIDTH,MIN_WINDOW_HEIGHT)
        central=QWidget(); self.setCentralWidget(central); outer=QHBoxLayout(central); outer.setContentsMargins(0,0,0,0); outer.setSpacing(0)
        self.sidebar=Sidebar(); self.sidebar.setFixedWidth(245); outer.addWidget(self.sidebar)
        content=QWidget(); col=QVBoxLayout(content); col.setContentsMargins(28,22,28,20); col.setSpacing(0)
        col.addWidget(Header()); self.stack=QStackedWidget(); col.addWidget(self.stack,1); outer.addWidget(content,1)
        self.pages={"dashboard":DashboardPage(),"expenses":ExpensesPage(),"income":IncomePage(),"bills":BillsPage(),
                    "budgets":BudgetsPage(),"reports":ReportsPage(),"settings":SettingsPage()}
        for page in self.pages.values(): self.stack.addWidget(page)
        self.sidebar.page_selected.connect(self.navigate); self.navigate("dashboard")
    def navigate(self,key):
        page=self.pages.get(key)
        if page is None: return
        self.stack.setCurrentWidget(page); self.sidebar.set_active(key)
        if hasattr(page,"refresh"):
            try: page.refresh()
            except Exception as e: QMessageBox.warning(self,"Refresh warning",str(e))
