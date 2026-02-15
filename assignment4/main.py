from parser import parse_input
from handlers import add_contact, change_contact, show_phone, show_all


def show_help():
    return (
        "Available commands:\n"
        "hello - show greeting\n"
        "add name phone - add new contact\n"
        "change name phone - change existing contact\n"
        "phone name - show phone number\n"
        "all - show all contacts\n"
        "exit / close - exit the program"
    )


def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    print("Type 'help' to see available commands.")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(contacts))

        elif command == "help":
            print(show_help())

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
