class BankAccount:
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance
    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
            return f"Deposit successful. Current balance:{self.balance}"
        else:
            return "Deposit failed. The deposit amount must be greater than 0."
    def withdraw(self,amount):
        if amount > self.balance:
            return "Insufficient balance."
        elif amount <= 0:
            return "The withdrawal amount must be greater than 0."
        else:
            self.balance -= amount
            return f"Withdrawal successful. Current balance:{self.balance}"

acc = BankAccount("小明", 100)
print(acc.deposit(50))   # 预期：存款成功，当前余额为：150
print(acc.withdraw(200))  # 预期：余额不足
print(acc.withdraw(80))  # 预期：取款成功，当前余额为：70