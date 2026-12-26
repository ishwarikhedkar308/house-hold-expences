from ui.dialogs.record_dialog import RecordDialog


class AddExpenseDialog(RecordDialog):
    def __init__(self, parent=None):
        super().__init__("expenses", parent)
