from ui.dialogs.record_dialog import RecordDialog


class AddBudgetDialog(RecordDialog):
    def __init__(self, parent=None):
        super().__init__("budgets", parent)
