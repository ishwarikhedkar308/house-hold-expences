from ui.pages.base_page import RecordsPage
class ExpensesPage(RecordsPage):
    def __init__(self,parent=None):
        super().__init__("expenses","Expenses","Track where your household money goes.",[('date', 'Date'), ('title', 'Description'), ('category', 'Category'), ('amount', 'Amount'), ('payment_method', 'Payment')],parent)
