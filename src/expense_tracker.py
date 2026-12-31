from datetime import date
from expense import Expense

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

    # list date?={date} category?={str}>
    def list(self, category: str | None = None, expense_date: date | None = None, page: int = 1, limit = 100):
        keys = ("id", "description", "category", "cost", "date")
        
        if page < 1:
            raise ValueError("List page must be 1 or greater")

        if limit < 1:
            raise ValueError("List limit must be 1 or greater")
        
        for key in keys:
            print(f"{key:^{len(key) * 2}}", end="")
        print()

        start = (page - 1) * limit
        end = start + limit

        for (expense_id, expense) in list(self.expenses.items())[start:end]:
            if category and expense_date:
                if expense.category == category and expense.date >= expense_date:
                    print(f"{expense_id:^{len('id') * 2}}{expense}")
            elif (category):
                if expense.category == category:
                    print(f"{expense_id:^{len('id') * 2}}{expense}")
            elif (expense_date):
                if expense.date >= expense_date:
                    print(f"{expense_id:^{len('id') * 2}}{expense}")
            else:
                print(f"{expense_id:^{len('id') * 2}}{expense}")

    def delete_expense(self, expense_id: int):
        try:
            self.expenses.pop(expense_id)
        except:
            raise ValueError("An invalid id was provided while deleting an expense")

    def summary(self):
        total = 0
        cat_map = {}

        for expense in self.expenses.values():
            cat_map[expense.category] = cat_map.get(expense.category, 0) + expense.cost

        for (cat, cost) in cat_map.items():
            print(f"{cat}: {cost / 100}")
            total += cost

        print(f"total: {total / 100}")
