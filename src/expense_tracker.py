from expense import Expense

class ExpenseTracker:
    expenses: dict[int, Expense]

    def __init__(self, expenses = None):
        self.expenses = {} if expenses is None else expenses

    def add_expense(self):
        pass

    def list(self):
        pass

    def delete(self):
       pass

    def summary(self):
       pass
