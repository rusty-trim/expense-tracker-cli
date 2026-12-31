from datetime import date
from decimal import Decimal
from expense import Expense
from expense_tracker import ExpenseTracker
from storage import load_data, save_data
from typing import Any
    
def print_help():
    print('add description="Food" cost=5.99 category="Groceries" date="2026-12-30": add a new expense')
    print('list category="Groceries" date="2026-12-30": list expenses')
    print('delete id=5: Delete an expense')
    print('summary date="2026-12-30": Summarize cost for each category')

def get_add_usage():
    return f"Usage: add description=\"Test\" cost=5.99 category=\"Test\" date=\"2026-12-30\""

def get_list_usage():
    return f"Usage: list"

def get_delete_usage():
    return f"Usage: delete=\"1\""

def eat_whitespace(text: str, start: int = 0) -> int:
    while start < len(text) and text[start] == " ":
        start += 1

    return start

def parse_key(text: str, usage: str, start: int = 0, keys: tuple[str, ...] = ()) -> tuple[int, str]:
    key = ""

    while start < len(text) and text[start] != "=":
        key += text[start] 
        start += 1

        start = eat_whitespace(text, start)

    if start == len(text) or text[start] != "=":
        raise ValueError(usage)

    start += 1

    if len(key) == 0 or (key not in keys):
        raise ValueError(usage)
            
    return (start, key)

def parse_value(text: str, start: int, type: str, usage: str) -> tuple[int, Any]:
    if start == len(text):
        raise ValueError(usage)

    value = ""

    match type:
        case "float" | "int":
            period_seen = False
            while start < len(text) and (("0" <= text[start] <= "9") or (type == "float" and text[start] == ".")):
                if text[start] == "." and period_seen and type == "float":
                    raise ValueError(usage)
                
                if text[start] == "." and type == "int":
                    raise ValueError(usage)

                value += text[start]
                    
                if period_seen is False:
                    period_seen = (text[start] == ".")
                    
                start += 1

            if len(value) == 0:
                raise ValueError(usage)

            try:
                value = Decimal(value) if type == "float" else int(value)
            except:
                raise ValueError("Failed to parse value of type float or int")
        case _:
            if start == len(text) or text[start] != "\"":
                raise ValueError(usage)

            start += 1

            while start < len(text) and text[start] != "\"":
                value += text[start]
                start += 1

            if start == len(text) or text[start] != "\"":
                raise ValueError(usage)

            start += 1
                
            if len(value) == 0:
                raise ValueError(usage)

            if type == "date":
                value = date.fromisoformat(value)

    return (start, value)

def add_cmd(command: str, tracker: ExpenseTracker):
    typing = {
        "description": "str",
        "cost": 'float',
        "category": "str",
        "date": "date"
    }

    keys: tuple[str, ...] = ("description", "category", "cost", "date")
    optional_keys: tuple[str] = ("date",)

    if len(command) == 0:
        raise ValueError(get_add_usage())

    data: dict[str, Any] = {}

    key_state = True 

    key = ""
    value: Any = None
    index = 0

    while index < len(command):
        if key_state is True:
            index = eat_whitespace(command, index)
            (index, key) = parse_key(command, get_add_usage(), index, keys)

            if key in data:
                raise ValueError(get_add_usage())

            index = eat_whitespace(command, index)
            key_state = False
        else:
            (index, value) = parse_value(command, index, typing[key], get_add_usage())
            data[key] = int(value * 100) if typing[key] == "float" else value
            index = eat_whitespace(command, index)
            key_state = True

    if value is None and len(key) != 0:
        raise ValueError(get_add_usage())

    for key in keys:
        if (key not in data) and (key not in optional_keys):
            raise ValueError(get_add_usage())

    tracker.add_expense(data["cost"], data["category"], data["description"], data.get("date"))
    save_data("data.json", tracker)

def list_cmd(command: str, tracker: ExpenseTracker):
    typing = {
        "page": "int",
        "limit": "int",
        "category": "str",
        "date": "date"
    }

    keys: tuple[str, ...] = ("page", "limit", "category", "date")
    optional_keys: tuple[str, ...] = ("page", "limit", "category", "date")

    data: dict[str, Any] = {}

    key_state = True

    key = ""
    value: Any = None
    index = 0

    while index < len(command):
        if key_state is True:
            index = eat_whitespace(command, index)

            if index == len(command):
                break

            (index, key) = parse_key(command, get_list_usage(), index, keys)
 
            if key in data:
                raise ValueError(get_list_usage())

            index = eat_whitespace(command, index)
            key_state = False
        else:
            (index, value) = parse_value(command, index, typing[key], get_list_usage())
            data[key] = value

            index = eat_whitespace(command, index)
            key_state = True

    if value is None and len(key) != 0:
        raise ValueError(get_list_usage())

    for key in keys:
        if (key not in data) and (key not in optional_keys):
            raise ValueError(get_list_usage())

    page: int = 1 if data.get("page") is None else data["page"]
    limit: int = 100 if data.get("limit") is None else data["limit"]
    category: str | None = data.get("category")
    expense_date: date | None = data.get("date")

    tracker.list(
        category, 
        expense_date,
        page,
        limit
    )

def delete_cmd(command: str, tracker: ExpenseTracker):
    typing = {
        "id": "int",
    }

    keys = ("id",)

    if len(command) == 0:
        raise ValueError(get_delete_usage())

    data: dict[str, Any] = {}

    key_state = True 

    key = ""
    value: Any = None
    index = 0

    while index < len(command):
        if key_state is True:
            index = eat_whitespace(command, index)
            (index, key) = parse_key(command, get_delete_usage(), index, keys)

            if key in data:
                raise ValueError(get_delete_usage())

            index = eat_whitespace(command, index)
            key_state = False
        else:
            (index, value) = parse_value(command, index, typing[key], get_delete_usage())
            data[key] = int(value * 100) if typing[key] == "float" else value
            index = eat_whitespace(command, index)
            key_state = True

    if value is None and len(key) != 0:
        raise ValueError(get_delete_usage())

    for key in keys:
        if (key not in data):
            raise ValueError(get_delete_usage())

    tracker.delete_expense(data["id"])
    save_data("data.json", tracker)

def summary_cmd(command: str, tracker: ExpenseTracker):
    tracker.summary()

if __name__ == "__main__":
    tracker: ExpenseTracker = load_data("data.json")

    while True:
        command = input("> ")
        args = command.split()
        
        if len(args) == 0:
            print_help()
            continue
        
        try:    
            match args[0].lower():
                case "add":
                    add_cmd(command.replace(f"{args[0]}", "", 1), tracker)
                case "list":
                    list_cmd(command.replace(f"{args[0]}", "", 1), tracker)
                case "delete":
                    delete_cmd(command.replace(f"{args[0]}", "", 1), tracker)
                case "summary":
                    summary_cmd(command.replace(f"{args[0]}", "", 1), tracker)
                case "quit":
                    break 
                case _:
                    print_help()
        except ValueError as e:
            print(e)

    save_data("data.json", tracker)
