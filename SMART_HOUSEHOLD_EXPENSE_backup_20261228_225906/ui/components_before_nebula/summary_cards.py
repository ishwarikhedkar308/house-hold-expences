from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QGridLayout
from ui.components.common import money

class SummaryCard(QFrame):
    def __init__(self,title,value,caption):
        super().__init__(); self.setObjectName("summaryCard")
        box=QVBoxLayout(self); box.setContentsMargins(18,16,18,16)
        a=QLabel(title); a.setObjectName("cardLabel")
        b=QLabel(money(value)); b.setObjectName("cardAmount")
        c=QLabel(caption); c.setObjectName("muted")
        box.addWidget(a); box.addWidget(b); box.addWidget(c)

class SummaryCards(QFrame):
    def __init__(self,data):
        super().__init__(); grid=QGridLayout(self); grid.setContentsMargins(0,0,0,0); grid.setSpacing(14)
        cards=[("Monthly income",data.get("monthly_income",0),"Received this month"),
               ("Monthly expenses",data.get("monthly_expenses",0),"Spent this month"),
               ("Remaining balance",data.get("balance",0),"Income minus expenses"),
               ("Upcoming bills",len(data.get("upcoming_bills",[])),"Payments approaching")]
        for i,args in enumerate(cards): grid.addWidget(SummaryCard(*args),0,i)
