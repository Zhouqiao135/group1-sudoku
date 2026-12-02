
def list_checker(mylist):
    geometric = True
    arithmetic = True
    fibonacci = True

    # Check geometric
    a = mylist[1] // mylist[0]
    for i in range(len(mylist) - 1):
        if mylist[i + 1] != a * mylist[i]:
            geometric = False
            break

    # Check arithmetic
    a = mylist[1] - mylist[0]
    for i in range(len(mylist) - 1):
        if mylist[i + 1] != mylist[i] + a:
            arithmetic = False
            break

    # Check Fibonacci
    for i in range(len(mylist) - 2):
        if mylist[i + 2] != mylist[i + 1] + mylist[i]:
            fibonacci = False
            break

    if geometric:
        return 0
    elif arithmetic:
        return 1
    elif fibonacci:
        return 2
    else:
        return -1

print(list_checker([1, 4, 5, 2, 3]))