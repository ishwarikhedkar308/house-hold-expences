from ui.dialogs.base_dialog import RecordDialog

class AddBillDialog(RecordDialog):
    def __init__(self, parent=None):
        super().__init__('Add bill', [('name', 'Bill name', 'text', None), ('amount', 'Amount', 'money', None), ('due_date', 'Due date', 'date', None), ('status', 'Status', 'combo', ['Upcoming', 'Paid', 'Overdue'])], parent)
