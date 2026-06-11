from entity.birthday import Birthday
from models.record import Record
from bot.error_decorator import input_error


@input_error
def add_contact(book, args):
    name, phone = args

    if book.find(name):
        return f'Contact {name} is already exists'

    record = Record(name)
    record.add_phone(phone)
    book.add_record(record)

    return f'Contact {name} added'


@input_error
def change_contact(book, args):
    if len(args) < 3:
        raise IndexError
    name, phone, new_phone = args

    record = book.find(name)
    if record is None:
        raise KeyError(name)

    record.edit_phone(phone, new_phone)

    return 'Contact updated'


@input_error
def show_contact(book, args):
    name = args[0]

    record = book.find(name)

    if record is None:
        raise KeyError(name)

    return record


def show_all_contacts(book):
    return book


@input_error
def add_birthday(book, args):
    if len(args) < 2:
        raise IndexError
    name, birthday = args

    record = book.find(name)

    if record is None:
        raise KeyError(name)

    record.birthday = Birthday(birthday)

    return 'Birthday added'


@input_error
def show_birthday(book, args) -> Birthday:
    name = args[0]

    record = book.find(name)
    if record is None:
        raise KeyError(name)

    return record.birthday


@input_error
def next_birthdays(book):
    return book.get_upcoming_birthdays()
