from PySide6.QtWidgets import QWidget,QVBoxLayout,QTableWidget,QTableWidgetItem,QHeaderView,QMessageBox
from ui.components.common import PageTitle,money
from ui.service_gateway import list_records,add_record
from ui.dialogs.record_dialog import RecordDialog

class RecordsPage(QWidget):
    def __init__(self,kind,title,subtitle,columns,parent=None):
        super().__init__(); self.kind=kind; self.columns=columns
        self.root=QVBoxLayout(self); self.root.setContentsMargins(28,24,28,28); self.root.setSpacing(16)
        self.table=QTableWidget(); self.table.setColumnCount(len(columns)); self.table.setHorizontalHeaderLabels([x[1] for x in columns])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch); self.table.verticalHeader().hide(); self.table.setAlternatingRowColors(True)
        self.root.addWidget(PageTitle(title,subtitle,"＋ Add new",self.add_item)); self.root.addWidget(self.table,1); self.refresh()
    def refresh(self):
        try:
            rows=list_records(self.kind); self.table.setRowCount(len(rows))
            for r,item in enumerate(rows):
                for c,(field,_) in enumerate(self.columns):
                    value=item.get(field,""); value=money(value) if field in ("amount","limit","spent") else value
                    self.table.setItem(r,c,QTableWidgetItem(str(value)))
        except Exception as exc: QMessageBox.critical(self,"Unable to load records",str(exc))
    def add_item(self):
        dialog=RecordDialog(self.kind,self)
        if dialog.exec():
            try: add_record(self.kind,dialog.payload()); self.refresh()
            except Exception as exc: QMessageBox.critical(self,"Unable to save",str(exc))
