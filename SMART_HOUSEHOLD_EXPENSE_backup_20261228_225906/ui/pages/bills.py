from ui.pages.base_page import RecordsPage
class BillsPage(RecordsPage):
    def __init__(self,parent=None):
        super().__init__("bills","Bills & reminders","Stay ahead of due dates and recurring payments.",[('name', 'Bill'), ('due_date', 'Due date'), ('amount', 'Amount'), ('status', 'Status'), ('category', 'Category')],parent)
