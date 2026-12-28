from ui.dialogs.record_dialog import RecordDialog


class AddIncomeDialog(RecordDialog):
    def __init__(self, parent=None):
        super().__init__("income", parent)
