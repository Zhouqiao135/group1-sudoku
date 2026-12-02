def identical_digits(num):
    for i in range(num,91):
        if i // 10 != i % 10:
            print(i,end=" ")
        else:
            print(i)
            break

identical_digits(66)