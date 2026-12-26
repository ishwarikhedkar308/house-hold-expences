from PySide6.QtWidgets import QDialog, QVBoxLayout, QFormLayout, QLineEdit, QDoubleSpinBox, QDateEdit, QComboBox, QDialogButtonBox, QLabel
from PySide6.QtCore import QDate
from config import CURRENCY_SYMBOL

class RecordDialog(QDialog):
    def __init__(self, title, fields, parent=None):
        super().__init__(parent); self.setWindowTitle(title); self.setMinimumWidth(420)
        self.form=QFormLayout(); self.inputs={}
        outer=QVBoxLayout(self); heading=QLabel(title); heading.setObjectName("dialogTitle"); outer.addWidget(heading); outer.addLayout(self.form)
        for key,label,kind,options in fields:
            if kind=="money":
                widget=QDoubleSpinBox(); widget.setMaximum(999999999); widget.setDecimals(2); widget.setPrefix(CURRENCY_SYMBOL+" ")
            elif kind=="date":
                widget=QDateEdit(QDate.currentDate()); widget.setCalendarPopup(True); widget.setDisplayFormat("yyyy-MM-dd")
            elif kind=="combo":
                widget=QComboBox(); widget.addItems(options)
            else:
                widget=QLineEdit(); widget.setPlaceholderText(label)
            self.inputs[key]=widget; self.form.addRow(label,widget)
        buttons=QDialogButtonBox(QDialogButtonBox.StandardButton.Save|QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.accept); buttons.rejected.connect(self.reject); outer.addWidget(buttons)
    def get_data(self):
        result={}
        for key,w in self.inputs.items():
            if isinstance(w,QDoubleSpinBox): result[key]=w.value()
            elif isinstance(w,QDateEdit): result[key]=w.date().toString("yyyy-MM-dd")
            elif isinstance(w,QComboBox): result[key]=w.currentText()
            else: result[key]=w.text().strip()
        return result
