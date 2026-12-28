from datetime import date

from expense import Expense
import hashlib
import random 

class ExpenseTracker:
    counter: int = 0
    expenses: dict[int, Expense]

    def __init__(self, expenses = None):
        self.expenses = {} if expenses is None else expenses

    def add_expense(self, cost: int, category: str, description: str, expense_date: date | None):
        self.expenses[self.counter + 1] = Expense(
            cost, 
            category, 
            description, 
            date.today() if expense_date is None else expense_date
        )

        self.counter += 1

    def list(self):
        pass

    def delete(self):
       pass

    def summary(self):
       pass
