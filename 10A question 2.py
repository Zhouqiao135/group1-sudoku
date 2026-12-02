class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print("Make:",self.make)
        print("Model:",self.model)
        print("Year:",self.year)

class Car(Vehicle):
    def __init__(self, make, model, year,miles_per_gallon):
        super().__init__(make, model, year)
        self.miles_per_gallon = miles_per_gallon

    def display_info(self):
        super().display_info()
        print("Miles Per Gallon:",self.miles_per_gallon)

new_car = Car("Toyota", "Rav4", 2015, 26)
new_car.display_info()