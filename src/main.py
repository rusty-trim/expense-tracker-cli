from datetime import date
from decimal import Decimal
from expense import Expense
from expense_tracker import ExpenseTracker
from storage import load_data, save_data
from typing import Any
    
def print_help():
    pass    

def get_add_usage():
    return f"Usage: add description=\"Test\" cost=5.99 category=\"Test\" date=\"12-2026\""

def eat_whitespace(text: str, start: int = 0) -> int:
    while start < len(text) and text[start] == " ":
        start += 1

    return start

def parse_key(text: str, start: int = 0, keys: tuple[str, ...] = ()) -> tuple[int, str]:
    key = ""
    start = eat_whitespace(text, start)

    while start < len(text) and text[start] != "=":
        key += text[start] 
        start += 1

        start = eat_whitespace(text, start)

    start += 1
    
    start = eat_whitespace(text, start)

    if len(key) == 0 or (key not in keys):
        print(1)
        raise ValueError(get_add_usage())
            
    return (start, key)

def parse_value(text: str, start: int, type: str, optional: bool = False) -> tuple[int, Any]:
    value = ""

    match type:
        case "float":
            period_seen = False
            while start < len(text) and (("0" <= text[start] <= "9") or text[start] == "."):
                if text[start] == "." and period_seen:
                    print("2")
                    raise ValueError(get_add_usage())

                value += text[start]
                    
                if period_seen is False:
                    period_seen = (text[start] == ".")
                    
                start += 1

            if len(value) == 0:
                print("3")
                raise ValueError(get_add_usage())

            return (start, Decimal(value))
        case _:
            if text[start] != "\"":
                print("4")
                raise ValueError(get_add_usage())

            start += 1

            while start < len(text) and text[start] != "\"":
                value += text[start]
                start += 1

            if start == len(text) or text[start] != "\"":
                print(5)
                raise ValueError(get_add_usage())

            start += 1
                
            if len(value) == 0:
                print("6")
                raise ValueError(get_add_usage())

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

    # cost: int, category: str, description: str, date: str
    # add description={str} cost={float} category={str} date={date}

    if len(command) == 0:
        raise ValueError(get_add_usage())

    data: dict[str, Any] = {}

    key_state = True 

    key = ""
    value = ""
    index = 0

    while index < len(command):
        if key_state is True:
            (index, key) = parse_key(command, index, keys)

            if key in data:
                raise ValueError(get_add_usage())

            key_state = False
        else:
            (index, value) = parse_value(command, index, typing[key])
            data[key] = int(value * 100) if typing[key] == "float" else value
            key_state = True

    for key in keys:
        if (key not in data.keys()) and (key not in optional_keys):
            raise ValueError(get_add_usage())

    tracker.add_expense(data["cost"], data["category"], data["description"], data.get("date"))

def list_cmd(args):
    pass

def delete_cmd(args):
    pass

def summarize_cmd(args):
    pass

if __name__ == "__main__":
    tracker: ExpenseTracker = load_data("data.json")

    while True:
        command = input("> ")
        args = command.split()
        
        try:
            match args[0].lower():
                case "add":
                    add_cmd(command.replace(f"{args[0]}", "", 1), tracker)
                case "list":
                    pass
                    # list_cmd(args)
                case "delete":
                    pass
                    # delete_cmd(args)
                case "summarize":
                    pass
                    # summarize_cmd(args)
                case "quit":
                    break 
                case _:
                    print_help()
        except ValueError as e:
            print(e)

    save_data("data.json", tracker)
