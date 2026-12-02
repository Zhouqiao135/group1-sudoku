def print_square(n):
    if n == 1:
        print("*")
        return 1
    if n == 3:
        print("***")
        print("* *")
        print("***")
        return 3
    for i in range(n):
        print("*", end="")
    print()
    for j in range(2,n):
        print("*"," "*(n-4),"*")
    for k in range(n):
        print("*", end="")
print_square(2)