first=int(input("First number: "))
second=int(input("Second number: "))
def divisible(first,second):
    if first%second==0 or second%first==0:
        return True
    else:
        return False

if divisible(first,second)==True:
    print("One is divisible by the other")
else:
    print("They are not divisible")
