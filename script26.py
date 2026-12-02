class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_item(self, name, quantity=1):
        if name not in self.items:
            self.items[name] = quantity
        else:
            self.items[name] += quantity

    def remove_item(self, name, quantity=1):
        if name in self.items:
            self.items[name] -= quantity

            if self.items[name] <= 0:
                del self.items[name]
        else:
            print("Item not available")

    def total_items(self):
        return sum(self.items.values())


cart = ShoppingCart()

cart.add_item("Apple", 3)
cart.add_item("Banana", 2)
cart.add_item("Apple", 2)
cart.remove_item("Banana", 2)

print(cart.items)
print(cart.total_items())
