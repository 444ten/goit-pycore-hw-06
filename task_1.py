from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value: str):
        self.validate(value)
        super().__init__(value)

    @staticmethod
    def validate(value: str):
        if not (value.isdigit() and len(value) == 10):
            raise ValueError("Phone number must contain exactly 10 digits")
        

class Record:
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones: list[Phone] = []

    def add_phone(self, phone: str):
        try:
            phone_obj = Phone(phone)
        except ValueError as e:
            print(f"[WARNING] Invalid phone skipped: {e}")
            return False
        self.phones.append(phone_obj)
        return True
    
    def remove_phone(self, phone: str):
        for p in self.phones:
            if p.value == phone:
                self.phones.remove(p)
                return True
        return False

    def edit_phone(self, old_phone: str, new_phone: str):
        for p in self.phones:
            if p.value == old_phone:
                try:
                    Phone.validate(new_phone)
                except ValueError as e:
                    print(f"[ERROR] Invalid edit phone: {e}")
                    return False
                
                p.value = new_phone
                return True
        return False

    def find_phone(self, phone: str):
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self):
        phones = "; ".join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones}"


class AddressBook(UserDict):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name: str) -> Record | None:
        return self.data.get(name)

    def delete(self, name: str):
        if name in self.data:
            del self.data[name]
            return True
        return False


def test():
    def print_all():
        print("=== All contacts ====")
        for name, record in book.data.items():
            print(record)
        print("=")

    book = AddressBook()

    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")
    john_record.add_phone("55555555550")
    book.add_record(john_record)

    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    print_all()

    john = book.find("John")
    print(john)
    john.edit_phone("1234567890", "1112223333")
    john.edit_phone("1112223333", "77788899900")
    print(john)

    found_phone = john.find_phone("5555555555")
    print(f"Found {john.name}: {found_phone}")

    book.delete("Jane")

    print_all()

if __name__ == "__main__":
    test()
