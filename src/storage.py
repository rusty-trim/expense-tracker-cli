from datetime import date
from expense import Expense
from expense_tracker import ExpenseTracker
import json
from typing import Any

def serialize(tracker: ExpenseTracker):
    
    data = {}

    data["counter"] = tracker.counter
    data["expenses"] = { 
        expense_id: {
            "cost": expense.cost,
            "category": expense.category,
            "description": expense.description,
            "date": expense.date.isoformat()
        } for (expense_id, expense) in tracker.expenses.items() 
    }

    return data

def deserialize(tracker: ExpenseTracker, data: dict[str, Any]) -> ExpenseTracker:
    tracker.counter = data["counter"]
    tracker.expenses = { 
        int(expense_id): Expense(
            expense["cost"], 
            expense["category"], 
            expense["description"], 
            date.fromisoformat(expense["date"])
        ) for (expense_id, expense) in data["expenses"].items() 
    }
    
    return tracker

def save_data(path: str, tracker: ExpenseTracker):
    with open(path, "w") as f:
        json.dump(serialize(tracker), f, indent=4)

def load_data(path: str) -> ExpenseTracker:
    tracker: ExpenseTracker = ExpenseTracker()
    try:
        with open(path, "r") as f:
            try:
                tracker = deserialize(tracker, json.load(f))
            except json.JSONDecodeError:
                raise ValueError(f"Malformed JSON at path {path}")
    except FileNotFoundError:

        return tracker

    return tracker
