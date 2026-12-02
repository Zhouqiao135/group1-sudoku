class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def get_annual_salary(self):
        return self.salary * 12
    def show_info(self):
        return f"Name:{self.name}, Salary:{12*self.salary}"
class Manager(Employee):
    def __init__(self,name,salary,bonus):
        super().__init__(name, salary)
        self.bonus = bonus
    def get_annual_salary(self):
        super().get_annual_salary()
        return self.bonus+self.salary*12
    def show_info(self):
        return f"Name:{self.name}, Salary:{self.bonus+self.salary*12}"

emp = Employee("Zhang", 8000)
print(emp.show_info())

mgr = Manager("Li", 15000, 30000)
print(mgr.show_info())




class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def get_annual_salary(self):
        return self.salary * 12

    def show_info(self):
        # 改进1：直接调用自身的方法获取年薪，避免重复写 * 12
        return f"Name:{self.name}, Salary:{self.get_annual_salary()}"

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def get_annual_salary(self):
        # 改进2：直接用 super().get_annual_salary() 的返回值加上奖金！
        return super().get_annual_salary() + self.bonus

    def show_info(self):
        # 改进3：直接调用重写后的 self.get_annual_salary()
        return f"Name:{self.name}, Salary:{self.get_annual_salary()}"