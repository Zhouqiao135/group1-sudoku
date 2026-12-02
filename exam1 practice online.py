def is_prime(n):
    for i in range(2, n):
        if n % i == 0:
            return False
        else:
            return True

def fizz_buzz_twist(n):
    for i in range(1,n+1):
        if is_prime(i)==True:
            print("prime")
        elif i % 3 == 0 and i % 5 != 0:
                print("Fizz")
        elif i % 5 == 0 and i % 3 != 0:
                print("Buzz")
        elif i % 3 == 0 and i % 5 == 0:
                print("FizzBuzz")
        else:
                print(i)

fizz_buzz_twist(15)