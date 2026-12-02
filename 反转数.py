number=int(input("Enter the number to reverse: "))
original=number
reverse=0
while number>0:
    digit=number%10
    reverse=reverse*10+digit
    number=number//10
print("Reversed number: ",reverse)