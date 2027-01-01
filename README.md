# Expense Tracker CLI
## Instructions
### Running the Project
#### Create the Python virtual environment
- macOS / Linux: `python3 -m venv .venv`
- Windows: `python -m venv .venv`

#### Activate the Python virtual environment
- macOS / Linux (Bash/Zsh): `source .venv/bin/activate`
- Windows (Command Prompt): `.venv\Scripts\activate.bat`
- Windows (PowerShell): `.venv\Scripts\Activate.ps1`

#### Install Modules
- `pip install pytest` (optional: needed only for running tests on the project)

To simplify things, you can simply run `make run` if make is available on your machine. Otherwise, you can execute `python src/main.py`

This project does use features from Python 3.10 so you will need that version or something newer.

### Running Tests
You can run `make test` or `python -m pytest`

## Design Choices
### Why use integers to represent cents?
This was done to ensure there were no rounding errors when calculating totals for cost of expenses.

### Why is there a `counter` field in `data.json`?
This was done because for IDs I am doing incrementation. On ExpenseTracker initialization I can refer to that value to find the next counter to ensure it continues where it left off.

## Challenges
While setting up the listing of the expenses. I made an error when designing the paging system. At first I was slicing the list before filtering was done. So I made sure to do the filtering before slicing the array to show the list in a page format.

## Known Limits 
The expense tracker allows costs with precision up to two decimal places such as 1.99, doing 1.999 will be reduced to 1.99 because multiplying by 100 and converting to an int chops off the rest of the number.

`data.json` is read from the current directory you are running the CLI tool.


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
- `list category={str} date={str} page={int} limit={int}`: list expenses (note: date is optional and lists expenses that occured on the data and afterwards)
- `delete id={int}`: Delete an expense
- `summary`: Summarize cost for each category

### File Structure
- `main.py`: Entry point, handles the commands
- `expense_tracker.py`: Holds ExpenseTracker class used for adding, listing, deleting, and summarizing expenses
- `expense.py`: Holds Expense class to represent the expenses themselves
- `storage.py`: Manages the serialization, deserialization, and persistent storage
