class Student:
    def __init__(self, name, savings, college):
        self.name = name
        self.savings = savings
        self.college = college
    def pay_tuition(self):
        print("You have successfully paid your tuition!")
        if self.savings - 20000<=0:
            return "You do not have enough savings to pay your tuition."
        else:
            return "You have successfully paid your tuition!"
    def print(self):
        return f"Student Name: {self.name},Student Savings: {self.savings-20000},Student University: {self.college}"

student = Student("John", 240000, "FSU")
print(student.pay_tuition())
print(student.print())