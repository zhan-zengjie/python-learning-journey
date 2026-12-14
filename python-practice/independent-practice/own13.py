import json


class AddressBook:
    def __init__(self):
        self.contacts = {}

    def add(self, name, phone):
        if name in self.contacts:
            return False
        self.contacts[name] = phone
        return True

    def find(self, name):
        return self.contacts.get(name)

    def delete(self, name):
        if name in self.contacts:
            self.contacts.pop(name)
            return True
        return False

    def show_all(self):
        for name, phone in sorted(self.contacts.items()):
            print(name, phone)

    def save(self, path="contacts.json"):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.contacts, f, ensure_ascii=False, indent=2)

    def load(self, path="contacts.json"):
        try:
            with open(path, "r", encoding="utf-8") as f:
                self.contacts = json.load(f)
        except FileNotFoundError:
            return


if __name__ == "__main__":
    a = AddressBook()
    a.add("王五", 1339292912)
    a.add("张三", 1339292911)
    print(a.add("张三", 1339292913))
    a.add("李四", 1339292914)
    print(a.find("赵六"))
    a.save()
    b = AddressBook()
    b.load()
    print(b.contacts)
    print(a.contacts)
    a.show_all()
