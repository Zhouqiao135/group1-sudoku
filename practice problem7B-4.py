def find_unique(*args):
    unique = {}
    for num in args:
        unique.intersection(set(num))
    return set(unique)

print(find_unique([1, 2, 3], [2, 3, 4], [3, 4, 5]))