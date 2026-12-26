from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure

class ExpenseChart(QWidget):
    def __init__(self, breakdown=None):
        super().__init__()
        layout = QVBoxLayout(self); layout.setContentsMargins(0, 0, 0, 0)
        self.figure = Figure(figsize=(5, 3), dpi=100); self.figure.patch.set_facecolor("white")
        self.canvas = FigureCanvasQTAgg(self.figure); layout.addWidget(self.canvas)
        self.update_data(breakdown or {})
    def update_data(self, breakdown):
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.set_facecolor("white")
        if breakdown and sum(float(v) for v in breakdown.values()) > 0:
            labels, values = list(breakdown.keys()), [float(v) for v in breakdown.values()]
            ax.pie(values, labels=labels, autopct="%1.0f%%", startangle=90,
                   textprops={"fontsize": 8, "color": "#344054"},
                   wedgeprops={"linewidth": 2, "edgecolor": "white"})
            ax.axis("equal")
        else:
            ax.text(.5, .5, "No expense data available", ha="center", va="center", color="#98A2B3")
            ax.axis("off")
        self.figure.tight_layout(); self.canvas.draw_idle()
