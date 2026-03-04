
from address_book import AddressBook
from functions_handler import (
    parse_input,
    add_contact,
    change_contact,
    show_contact,
    show_all_contacts,
    add_birthday,
    show_birthday,
    birthdays,
)


COMMANDS = {
    "add": add_contact,
    "change": change_contact,
    "phone": show_contact,
    "all": show_all_contacts,
    "add-birthday": add_birthday,
    "show-birthday": show_birthday,
    "birthdays": birthdays,
}


def main():

    book = AddressBook()

    print("Welcome to the assistant bot!")

    while True:

        user_input = input("Enter a command: ").strip()
        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print("Good bye!")
            break

        if command == "hello":
            print("How can I help you?")
            continue

        handler = COMMANDS.get(command)

        if handler is None:
            print("Invalid command")
            continue

        print(handler(args, book))


if __name__ == "__main__":
    main()