from datetime import date

class Expense:
    def __init__(self, cost: int, category: str, description: str, date: date):
        self.cost = cost
        self.category = category
        self.description = description
        self.date = date
