from ui.dialogs.base_dialog import RecordDialog

class AddIncomeDialog(RecordDialog):
    def __init__(self, parent=None):
        super().__init__('Add income', [('description', 'Source / description', 'text', None), ('amount', 'Amount', 'money', None), ('category', 'Category', 'combo', ['Salary', 'Business', 'Interest', 'Gift', 'Other']), ('date', 'Date', 'date', None)], parent)
