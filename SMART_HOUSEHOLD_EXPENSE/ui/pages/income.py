from ui.pages.base_page import RecordsPage
class IncomePage(RecordsPage):
    def __init__(self,parent=None):
        super().__init__("income","Income","Keep household income sources in one place.",[('date', 'Date'), ('source', 'Source'), ('amount', 'Amount'), ('notes', 'Notes')],parent)
