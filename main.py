from entity.birthday import Birthday
from models.addressBook import AddressBook
from models.record import Record
from bot.command_handler import add_contact, change_contact, show_contact, show_all_contacts, add_birthday, \
    next_birthdays, \
    show_birthday
from bot.bot_menu import bot_menu


def parse_input(user_input):
    if not user_input:
        return "", []
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def main():
    book = AddressBook()
    #from_old_book(book)

    print(bot_menu())

    while True:
        user_input = input('Enter a command: ')
        command, *args = parse_input(user_input)

        match command:
            case 'start':
                print('Hello! How can I help you?')
            case 'add':
                print(add_contact(book, args))
            case 'change':
                print(change_contact(book, args))
            case 'phone':
                print(show_contact(book, args))
            case 'all':
                print(show_all_contacts(book))
            case 'add-birthday':
                print(add_birthday(book, args))
            case 'show-birthday':
                print(show_birthday(book, args))
            case 'birthdays':
                print(next_birthdays(book))
            case 'exit' | 'close':
                print('Goodbye!')
                break
            case _:
                print(f'Unknown command: {command}')


def from_old_book(book):
    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")
    john_record.add_birthday(Birthday("25.03.2020"))
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    jane_record.add_birthday(Birthday("13.06.2010"))
    book.add_record(jane_record)

    yan_record = Record("Yan")
    yan_record.add_phone("0000000000")
    yan_record.add_birthday(Birthday("12.06.2012"))
    book.add_record(yan_record)

    return book


if __name__ == '__main__':
    main()
