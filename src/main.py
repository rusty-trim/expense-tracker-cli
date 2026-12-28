def print_help():
    pass

def add_cmd(args):
    pass

def list_cmd(args):
    pass

def delete_cmd(args):
    pass

def summarize_cmd(args):
    pass

if __name__ == "__main__":
    command = input("> ")
    args = command.split()

    if len(args) == 0:
        args = [""]

    match args[0].lower():
        case "add":
            add_cmd(args)
        case "list":
            list_cmd(args)
        case "delete":
            delete_cmd(args)
        case "summarize":
            summarize_cmd(args)
        case _:
            print_help()
