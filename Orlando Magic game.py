budget=float(input("What is your budget? "))
basictickets=float(input("How many basic tickets would you like to purchase? "))
lowertickets=float(input("How many lower level tickets would you like to purchase? "))
hotdog=float(input("How many hot dogs would you like to purchase? "))
fountaindrinks=float(input("How many fountain drinks would you like to purchase? "))
jerseys=float(input("How many jersey would you like to purchase? "))

price=25.63*basictickets+75.34*lowertickets+9.10*hotdog+6.99*fountaindrinks+115.78*jerseys
differ=budget-price
if price<=budget:
    print(f"You are within the budget! You have {abs(differ)} leftover to spend.")
else:
    print(f"You are over the budget! You have spent {abs(differ)} over the budget.")