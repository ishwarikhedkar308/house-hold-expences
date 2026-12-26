from PySide6.QtWidgets import QDialog,QVBoxLayout,QFormLayout,QLineEdit,QComboBox,QDoubleSpinBox,QDateEdit,QTextEdit,QDialogButtonBox,QLabel
from PySide6.QtCore import QDate

class RecordDialog(QDialog):
    def __init__(self,kind,parent=None):
        super().__init__(parent); self.kind=kind; self.fields={}; self.setWindowTitle("Add record"); self.setMinimumWidth(420)
        root=QVBoxLayout(self); note=QLabel("Enter the details below. Amounts are in Indian Rupees."); note.setObjectName("muted"); root.addWidget(note)
        form=QFormLayout(); root.addLayout(form)
        if kind=="expenses":
            self._line(form,"title","Description"); self._combo(form,"category",["Groceries","Housing","Transport","Utilities","Healthcare","Shopping","Other"])
            self._amount(form); self._combo(form,"payment_method",["UPI","Cash","Card","Bank transfer","Other"]); self._date(form); self._text(form,"notes")
        elif kind=="income":
            self._line(form,"source","Income source"); self._amount(form); self._date(form); self._text(form,"notes")
        elif kind=="bills":
            self._line(form,"name","Bill name"); self._combo(form,"category",["Utilities","Housing","Internet","Insurance","Subscriptions","Other"])
            self._amount(form); self._date(form,"due_date")
        else:
            self._combo(form,"category",["Groceries","Housing","Transport","Utilities","Healthcare","Shopping","Other"]); self._amount(form,"limit")
        buttons=QDialogButtonBox(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Save)
        buttons.accepted.connect(self.accept); buttons.rejected.connect(self.reject); root.addWidget(buttons)
    def _line(self,form,key,label):
        w=QLineEdit(); self.fields[key]=w; form.addRow(label,w)
    def _combo(self,form,key,options):
        w=QComboBox(); w.addItems(options); self.fields[key]=w; form.addRow(key.replace("_"," ").title(),w)
    def _amount(self,form,key="amount"):
        w=QDoubleSpinBox(); w.setRange(.01,999999999); w.setDecimals(2); w.setPrefix("₹ "); self.fields[key]=w
        form.addRow("Amount" if key=="amount" else "Monthly limit",w)
    def _date(self,form,key="date"):
        w=QDateEdit(); w.setCalendarPopup(True); w.setDate(QDate.currentDate()); self.fields[key]=w
        form.addRow("Date" if key=="date" else "Due date",w)
    def _text(self,form,key):
        w=QTextEdit(); w.setMaximumHeight(70); self.fields[key]=w; form.addRow("Notes",w)
    def payload(self):
        out={}
        for k,w in self.fields.items():
            if isinstance(w,QLineEdit): out[k]=w.text().strip()
            elif isinstance(w,QComboBox): out[k]=w.currentText()
            elif isinstance(w,QDoubleSpinBox): out[k]=w.value()
            elif isinstance(w,QDateEdit): out[k]=w.date().toString("yyyy-MM-dd")
            elif isinstance(w,QTextEdit): out[k]=w.toPlainText().strip()
        return out
