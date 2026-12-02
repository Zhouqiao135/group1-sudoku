class ElectronicDevice:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    def display_info(self):
        print("Brand:",self.brand)
        print("Model:",self.model)
        print("Year:",self.year)
class Laptop(ElectronicDevice):
    def __init__(self, brand, model, year, battery_life):
        super().__init__()
        self.battery_life = battery_life

    def display_info(self):
        print("Brand:",self.brand)
        print("Model:",self.model)
        print("Year:",self.year)
        print("Battery life:",self.battery_life)