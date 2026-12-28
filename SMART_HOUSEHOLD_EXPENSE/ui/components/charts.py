from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from matplotlib.colors import LinearSegmentedColormap
from PySide6.QtWidgets import QWidget, QVBoxLayout


class ExpenseChart(QWidget):

    def __init__(self, data=None):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.figure = Figure(
            figsize=(6, 3.5),
            dpi=100,
            facecolor="#222140"
        )

        self.canvas = FigureCanvasQTAgg(self.figure)
        layout.addWidget(self.canvas)

        self.update_data(data or [])

    def update_data(self, data):

        self.figure.clear()

        ax = self.figure.add_subplot(111)
        ax.set_facecolor("#222140")

        labels = [
            str(item.get("category", "Other"))
            for item in data
        ]

        values = [
            float(item.get("amount", 0) or 0)
            for item in data
        ]

        # Remove categories with zero or negative values
        chart_data = [
            (label, value)
            for label, value in zip(labels, values)
            if value > 0
        ]

        if chart_data:

            labels = [item[0] for item in chart_data]
            values = [item[1] for item in chart_data]

            # Blue-to-purple gradient
            gradient = LinearSegmentedColormap.from_list(
                "shf_gradient",
                [
                    "#4DB1FF",
                    "#3289F5",
                    "#596CF0",
                    "#7876FD",
                    "#A16BFF"
                ]
            )

            colors = [
                gradient(i / max(len(values) - 1, 1))
                for i in range(len(values))
            ]

            bars = ax.bar(
                range(len(labels)),
                values,
                width=0.58,
                color=colors,
                edgecolor="none",
                zorder=3
            )

            # Amount labels above bars
            for bar, value in zip(bars, values):

                ax.annotate(
                    f"Rs. {value:,.0f}",
                    xy=(
                        bar.get_x() + bar.get_width() / 2,
                        bar.get_height()
                    ),
                    xytext=(0, 7),
                    textcoords="offset points",
                    ha="center",
                    va="bottom",
                    color="#FFFFFF",
                    fontsize=8,
                    fontweight="bold"
                )

            ax.set_xticks(range(len(labels)))
            ax.set_xticklabels(
                labels,
                rotation=25,
                ha="right",
                color="#D5D5F2",
                fontsize=8
            )

            ax.set_ylabel(
                "Expense amount",
                color="#A6A6C2",
                fontsize=9
            )

            ax.tick_params(
                axis="y",
                colors="#A6A6C2",
                labelsize=8
            )

            ax.grid(
                axis="y",
                color="#49466F",
                linestyle="--",
                linewidth=0.6,
                alpha=0.6,
                zorder=0
            )

            ax.set_ylim(
                0,
                max(values) * 1.22
            )

            # Remove unnecessary borders
            for spine in ax.spines.values():
                spine.set_visible(False)

            ax.set_axisbelow(True)

        else:

            ax.text(
                0.5,
                0.5,
                "No expense data yet",
                ha="center",
                va="center",
                color="#A6A6C2",
                fontsize=11,
                transform=ax.transAxes
            )

            ax.axis("off")

        self.figure.tight_layout(pad=2)
        self.canvas.draw()
