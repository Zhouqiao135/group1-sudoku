price = float(input("Enter the price of the item: "))
tax = float(input("Enter the sales tax percentage: "))

total = price * (1 + tax / 100)

print(f"Your total is ${total:.2f}")