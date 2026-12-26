from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QHBoxLayout, QPushButton

def money(value):
    try: return f"₹{float(value):,.2f}"
    except (TypeError, ValueError): return "₹0.00"

class PageTitle(QFrame):
    def __init__(self, title, subtitle="", action_text=None, action=None):
        super().__init__()
        row=QHBoxLayout(self); row.setContentsMargins(0,0,0,12)
        col=QVBoxLayout(); h=QLabel(title); h.setObjectName("pageTitle"); col.addWidget(h)
        if subtitle:
            s=QLabel(subtitle); s.setObjectName("muted"); col.addWidget(s)
        row.addLayout(col); row.addStretch()
        if action_text:
            b=QPushButton(action_text); b.setObjectName("primaryButton"); b.clicked.connect(action); row.addWidget(b)

class Panel(QFrame):
    def __init__(self, title=None):
        super().__init__(); self.setObjectName("panel")
        self.layout_box=QVBoxLayout(self); self.layout_box.setContentsMargins(18,16,18,18); self.layout_box.setSpacing(12)
        if title:
            label=QLabel(title); label.setObjectName("panelTitle"); self.layout_box.addWidget(label)
