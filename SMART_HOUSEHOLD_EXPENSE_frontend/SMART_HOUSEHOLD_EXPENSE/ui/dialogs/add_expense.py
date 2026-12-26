from ui.dialogs.base_dialog import RecordDialog

class AddExpenseDialog(RecordDialog):
    def __init__(self, parent=None):
        super().__init__('Add expense', [('description', 'Description', 'text', None), ('amount', 'Amount', 'money', None), ('category', 'Category', 'combo', ['Food', 'Housing', 'Transport', 'Utilities', 'Healthcare', 'Shopping', 'Other']), ('date', 'Date', 'date', None), ('payment_method', 'Payment method', 'combo', ['Cash', 'UPI', 'Debit card', 'Credit card', 'Bank transfer'])], parent)
