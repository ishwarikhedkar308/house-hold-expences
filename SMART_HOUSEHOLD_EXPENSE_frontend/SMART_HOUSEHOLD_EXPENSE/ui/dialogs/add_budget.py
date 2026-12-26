from ui.dialogs.base_dialog import RecordDialog

class AddBudgetDialog(RecordDialog):
    def __init__(self, parent=None):
        super().__init__('Add budget', [('category', 'Category', 'combo', ['Food', 'Housing', 'Transport', 'Utilities', 'Healthcare', 'Shopping', 'Other']), ('limit', 'Budget limit', 'money', None)], parent)
