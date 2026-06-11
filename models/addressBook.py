from collections import UserDict
from datetime import date, datetime, timedelta

from models.record import Record


class AddressBook(UserDict):

    def __str__(self):
        return "\n".join(str(record) for record in self.data.values())

    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name: str) -> Record | None:
        return self.data.get(name, None)

    def delete(self, name: str):
        self.data.pop(name, None)

    def get_upcoming_birthdays(self):
        upcoming_birthdays = []
        today = date.today()
        next_week = today + timedelta(days=7)

        for record in self.data.values():
            if record.birthday is None:
                continue

            birthday = datetime.strptime(record.birthday.value, "%d.%m.%Y").date()
            birthday_this_year = birthday.replace(year=today.year)
            if birthday_this_year < today:
                birthday_this_year = birthday.replace(year=today.year + 1)

            if today <= birthday_this_year <= next_week:
                cong_date = self.__adjust_for_weekend(birthday_this_year)
                upcoming_birthdays.append({
                    "name": record.name.value,
                    "birthday": datetime.strftime(cong_date, "%d.%m.%Y")
                })
        return upcoming_birthdays

    @staticmethod
    def __adjust_for_weekend(birthday):
        if birthday.weekday() == 5:
            return birthday + timedelta(days=2)
        if birthday.weekday() == 6:
            return birthday + timedelta(days=1)
        return birthday
