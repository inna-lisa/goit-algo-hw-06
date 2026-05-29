from entity.Name import Name
from entity.Phone import Phone


class Record:
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone: str):
        if phone not in self.phones:
            self.phones.append(Phone(phone))

    def remove_phone(self, phone: str):
        phone_obj  = self.find_phone(phone)
        if phone is not None:
            self.phones.remove(phone_obj)

    def edit_phone(self, old_phone, new_phone):
        phone  = self.find_phone(old_phone)
        if phone is None:
            raise ValueError("Phone not found")
        self.phones.append(Phone(new_phone))
        self.phones.remove(phone)

    def find_phone(self, phone: str) -> Phone | None:
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"
