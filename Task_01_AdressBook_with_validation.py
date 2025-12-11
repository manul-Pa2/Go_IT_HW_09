from collections import UserDict


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    # логіку додамо у наступному завданні згідно з ТЗ
    pass


class Phone(Field):
    def __init__(self, value):
        value_str = str(value)
        if not self._validate(value_str):
            raise ValueError("Phone number must contain exactly 10 digits.")
        super().__init__(value_str)

    @staticmethod
    def _validate(value: str) -> bool:      # Перевірка: рівно 10 символів і всі цифри
        return len(value) == 10 and value.isdigit()


class Record:
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones: list[Phone] = []

    def add_phone(self, phone: str):   # Додати новий телефон до запису.
        self.phones.append(Phone(phone))

    def remove_phone(self, phone: str):    # Видаляємо телефон за значенням. Якщо немає — нічого не робимо.
        for p in self.phones:
            if p.value == phone:
                self.phones.remove(p)
                break

    def edit_phone(self, old_phone: str, new_phone: str):     # Замінюємо old_phone на new_phone (з валідацією нового номера)
        for i, p in enumerate(self.phones):
            if p.value == old_phone:         # Створюємо новий Phone (тут відпрацює валідація)
                self.phones[i] = Phone(new_phone)
                break

    def find_phone(self, phone: str) -> Phone | None:     # Пошук об'єкта Phone за номером.
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    def add_record(self, record: Record):     # Додати запис до адресної книги.
        self.data[record.name.value] = record

    def find(self, name: str) -> Record | None:   # Знайти запис за ім'ям.
        return self.data.get(name)

    def delete(self, name: str):   # Видалити запис за ім'ям, якщо він існує.
        if name in self.data:
            del self.data[name]
