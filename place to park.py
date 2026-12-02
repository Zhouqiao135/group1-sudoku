hours=int(input("How many hours? "))
if hours<=5:
    cost1=hours*10
elif 5<hours<=10:
    cost1=50+(hours-5)*15
else:
    cost1=125+(hours-10)*20

if hours<=5:
    cost2=7+hours*9
elif 5<hours<=10:
    cost2=7+45+(hours-5)*14
else:
    cost2=7+115+(hours-10)*18

if cost1<=cost2:
    print("Plan: Basic")
    print("Cost: $",cost1)
    print("Savings: $",abs(cost1-cost2))
else:
    print("Plan: Premium")
    print("Cost: $",cost2)
    print("Savings: $",abs(cost2-cost1))