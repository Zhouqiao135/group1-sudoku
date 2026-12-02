def _prime(n):
    if n == 1:
        return False
    if n == 2:
        return True
    for i in range(2,n):
        if n % i == 0:
            print("not prime")
            break
        else:
            print("prime")
_prime(5)