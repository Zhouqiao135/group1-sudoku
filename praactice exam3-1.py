class PhoneBook:
    def __init__(self):
        self.phonebook = {}
    def add_contact(self, name, number):
        self.phonebook[name] = number
        self.phonebook[number] = name
    def who_is(self, number):
        if number in self.phonebook:
            return self.phonebook[number]
    def get_number(self, name):
        if name in self.phonebook:
            return self.phonebook[name]

phonebook = PhoneBook()

phonebook.add_contact("alice", "012-345-6789")

phonebook.add_contact("bob", "111-222-3333")

print(phonebook.who_is("111-222-3333"))

print(phonebook.get_number("alice"))