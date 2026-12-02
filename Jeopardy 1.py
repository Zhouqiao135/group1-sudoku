class User:
    def __init__(self,id,name,password):
        self.id = id
        self.name = name
        self.password = password

    def print_data(self):
        print(f"Name: {self.name}, ID: {self.id}")

    def login(self, password_attempt: str):
        return self.password == password_attempt

class salesperson(User):
    def __init__(self,id,name,password,office):
        super().__init__(id, name, password)
        self.office = office

    def print_data(self):
        print(f"Name: {self.name}, ID: {self.id}, Office: {self.office}")

class Customer(User):
    def __init__(self,id,name,password,max_budget):
        super().__init__(id, name, password)
        self.max_budget = max_budget

    def can_purchase(self, cost: int) -> bool:
        return cost <= self.max_budget