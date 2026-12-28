# Expense Tracker CLI

## Project Specs

### Structure of JSON
```json
{
    "counter": <int>,
    "expenses": {
        "id:<str>": {
            "description": <str>,
            "cost": <int>,
            "category": <str>,
            "date": <str>
        },
    }
}
```

### Commands
- `add description={str} cost={float} category={str} date={date}`: add a new expense
- `list date?={date} category?={str} page?={1} limit?={10}>`: list expenses
- `delete id={int}`: Delete an expense
- `summarize date={date}`: Summarize cost for each category

### File Structure
- `main.py`: Entry point, handles the commands
- `expense_tracker.py`: Holds ExpenseTracker class used for adding, listing, deleting, and summarizing expenses
- `expense.py`: Holds Expense class to represent the expenses themselves
- `storage.py`: Manages the serialization, deserialization, and persistent storage
