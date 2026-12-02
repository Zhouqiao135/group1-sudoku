class Inventory:
    def __init__(self):
        self.items = {}
    def add_stock(self, name, quantity):
        if name not in self.items:
            self.items[name] = quantity
        else:
            self.items[name] += quantity
    def sell_item(self, name, quantity):
        if name not in self.items:
            print("Item not found")
        elif self.items[name] < quantity:
            print("Not enough stock")
        else:
            self.items[name] -= quantity
    def check_stock(self, name):
        if name not in self.items:
            return 0
        else:
            return self.items[name]
    def total_stock(self):
        return sum(self.items.values())

store = Inventory()

store.add_stock("Apple", 20)
store.add_stock("Banana", 15)
store.add_stock("Apple", 10)

store.sell_item("Apple", 5)
store.sell_item("Banana", 20)

print(store.items)
print(store.check_stock("Apple"))
print(store.total_stock())