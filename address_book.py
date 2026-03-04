"""Address book models for the assistant bot"""


from collections import UserDict
from datetime import datetime, timedelta


class Field:

    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):

    def __init__(self, value):
        value = value.strip()
        if not value:
            raise ValueError("Name cannot be empty")
        super().__init__(value)


class Phone(Field):

    def __init__(self, value):
        self.value = value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        new_value = new_value.strip()

        if not (new_value.isdigit() and len(new_value) == 10):
            raise ValueError("Phone number must contain exactly 10 digits")

        self._value = new_value


class Birthday(Field):

    def __init__(self, value):
        try:
            self.date = datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")

    def __str__(self):
        return self.date.strftime("%d.%m.%Y")


class Record:

    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def find_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                return p

        raise ValueError("Phone not found")

    def remove_phone(self, phone):
        self.phones.remove(self.find_phone(phone))

    def edit_phone(self, old_phone, new_phone):
        self.find_phone(old_phone).value = new_phone

    def add_birthday(self, birthday):
        self.birthday = Birthday(birthday)

    def __str__(self):
        phones = "; ".join(p.value for p in self.phones)
        birthday = f", birthday: {self.birthday}" if self.birthday else ""
        return f"Contact name: {self.name.value}, phones: {phones}{birthday}"


class AddressBook(UserDict):

    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        if name not in self.data:
            raise KeyError("Contact not found")

        del self.data[name]

    def get_upcoming_birthdays(self):

        today = datetime.today().date()
        end_date = today + timedelta(days=6)

        result = []

        for record in self.data.values():

            if record.birthday is None:
                continue

            birthday = record.birthday.date.replace(year=today.year)

            if birthday < today:
                birthday = birthday.replace(year=today.year + 1)

            if not (today <= birthday <= end_date):
                continue

            congratulation_date = birthday

            if congratulation_date.weekday() >= 5:
                # weekend → move greeting to Monday
                congratulation_date += timedelta(days=(7 - congratulation_date.weekday()))

            result.append({
                "name": record.name.value,
                "congratulation_date": congratulation_date.strftime("%d.%m.%Y")
            })

        return result