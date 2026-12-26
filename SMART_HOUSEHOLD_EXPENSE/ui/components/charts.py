from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PySide6.QtWidgets import QWidget, QVBoxLayout

class ExpenseChart(QWidget):
    def __init__(self,data=None):
        super().__init__(); layout=QVBoxLayout(self); layout.setContentsMargins(0,0,0,0)
        self.figure=Figure(figsize=(5,3),dpi=100); self.canvas=FigureCanvasQTAgg(self.figure); layout.addWidget(self.canvas)
        self.update_data(data or [])
    def update_data(self,data):
        self.figure.clear(); ax=self.figure.add_subplot(111)
        labels=[str(x.get("category","Other")) for x in data]
        values=[float(x.get("amount",0)) for x in data]
        if values and sum(values)>0:
            ax.pie(values,labels=labels,autopct="%1.0f%%",startangle=90,textprops={"fontsize":8},wedgeprops={"width":0.42})
            ax.axis("equal")
        else:
            ax.text(.5,.5,"No expense data yet",ha="center",va="center"); ax.axis("off")
        self.figure.tight_layout(); self.canvas.draw()
