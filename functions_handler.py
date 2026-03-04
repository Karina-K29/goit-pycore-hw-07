"""Command handlers for the assistant bot"""


from typing import Callable
from address_book import AddressBook, Record


def input_error(func: Callable) -> Callable:
    # Decorator that converts common input errors into user-friendly messages

    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except IndexError:
            return "Enter required arguments"

        except KeyError:
            return "Contact not found"

        except ValueError as e:
            return str(e)

    return inner


def parse_input(user_input):
    parts = user_input.split()

    if not parts:
        return "", []

    return parts[0].lower(), parts[1:]


@input_error
def add_contact(args, book: AddressBook):
    name, phone = args
    record = book.find(name)

    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added"

    else:
        message = "Contact updated"

    record.add_phone(phone)

    return message


@input_error
def change_contact(args, book: AddressBook):
    name, old_phone, new_phone = args

    record = book.find(name)

    if record is None:
        raise KeyError

    record.edit_phone(old_phone, new_phone)

    return "Contact updated"


@input_error
def show_contact(args, book: AddressBook):
    name = args[0]

    record = book.find(name)

    if record is None:
        raise KeyError

    return "; ".join(p.value for p in record.phones)


@input_error
def show_all_contacts(args, book: AddressBook):

    if not book.data:
        return "Contact book is empty"

    return "\n".join(str(record) for record in book.data.values())


@input_error
def add_birthday(args, book: AddressBook):
    name, birthday = args

    record = book.find(name)

    if record is None:
        raise KeyError

    record.add_birthday(birthday)

    return "Birthday added"


@input_error
def show_birthday(args, book: AddressBook):
    name = args[0]

    record = book.find(name)

    if record is None:
        raise KeyError

    if record.birthday is None:
        return "Birthday not set"

    return str(record.birthday)


@input_error
def birthdays(args, book: AddressBook):

    upcoming = book.get_upcoming_birthdays()

    if not upcoming:
        return "No birthdays next week"

    return "\n".join(
        f"{item['name']}: {item['congratulation_date']}"
        for item in upcoming
    )