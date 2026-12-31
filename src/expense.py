from datetime import date as _date

class Expense:
    def __init__(self, cost: int, category: str, description: str, date: _date):
        self.cost = cost
        self.category = category
        self.description = description
        self.date = date

    def __str__(self):
        return f"{self.description:^{len('description') * 2}}{self.category:^{len('category') * 2}}{float(self.cost) / 100:^{len('cost') * 2}}{self.date.isoformat():^{len('date') * 2}}"
