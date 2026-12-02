number=int(input("Enter a positive non-zero integer "))
value=0
total=0
for i in range(1, 2*number+1):
    value=value+((i**2/2-i**3/3)/i**3)

total=value*((1+number)*number)/2
print(f"The value of the series for N = {number} is {total:.2f}")