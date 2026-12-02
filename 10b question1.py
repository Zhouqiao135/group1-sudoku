def linear_search(items, key):
    found = False

    for item in items:
        if item == key:
            found=True
            return found
    return found

print(linear_search([1, 2, 3, 5, 10], 7))