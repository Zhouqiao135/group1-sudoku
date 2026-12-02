def collatz_count(num):
    # Base case
    if num == 1:
        return 1

    # Recursive case
    if num % 2 == 0:
        return 1 + collatz_count(num // 2)
    else:
        return 1 + collatz_count(3 * num + 1)
