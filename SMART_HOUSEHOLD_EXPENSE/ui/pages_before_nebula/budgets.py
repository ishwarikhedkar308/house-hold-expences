from ui.pages.base_page import RecordsPage
class BudgetsPage(RecordsPage):
    def __init__(self,parent=None):
        super().__init__("budgets","Budgets","Set category limits and monitor spending.",[('category', 'Category'), ('limit', 'Monthly limit'), ('spent', 'Spent')],parent)
