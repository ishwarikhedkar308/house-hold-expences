from ui.dialogs.record_dialog import RecordDialog


class AddBillDialog(RecordDialog):
    def __init__(self, parent=None):
        super().__init__("bills", parent)
