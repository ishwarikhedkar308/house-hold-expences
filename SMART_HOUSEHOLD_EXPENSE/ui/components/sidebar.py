from PySide6.QtWidgets import QFrame,QVBoxLayout,QLabel,QPushButton,QSpacerItem,QSizePolicy
from PySide6.QtCore import Signal

class Sidebar(QFrame):
    page_selected=Signal(str)
    ITEMS=[("⌂","Dashboard","dashboard"),("↘","Expenses","expenses"),("↗","Income","income"),
           ("▣","Bills & reminders","bills"),("◫","Budgets","budgets"),("▥","Reports","reports"),("⚙","Settings","settings")]
    def __init__(self):
        super().__init__(); self.setObjectName("sidebar")
        box=QVBoxLayout(self); box.setContentsMargins(18,24,18,20); box.setSpacing(8)
        brand=QLabel("smart\nhousehold"); brand.setObjectName("brand"); box.addWidget(brand)
        cap=QLabel("PERSONAL FINANCE"); cap.setObjectName("sidebarCaption"); box.addWidget(cap); box.addSpacing(28)
        self.buttons={}
        for icon,label,key in self.ITEMS:
            b=QPushButton(f"  {icon}     {label}"); b.setObjectName("navButton"); b.setCheckable(True)
            b.clicked.connect(lambda checked=False,k=key:self.page_selected.emit(k)); self.buttons[key]=b; box.addWidget(b)
        box.addItem(QSpacerItem(10,10,QSizePolicy.Policy.Minimum,QSizePolicy.Policy.Expanding))
        foot=QLabel("Your money, in focus."); foot.setObjectName("sidebarFoot"); box.addWidget(foot)
        self.set_active("dashboard")
    def set_active(self,key):
        for name,b in self.buttons.items(): b.setChecked(name==key)
