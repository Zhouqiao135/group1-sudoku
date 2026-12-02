def binary_search(lists, item):
    low = 0
    high = len(lists)-1

    while low <= high:
        mid = (low+high)//2
        if lists[mid] == item:
            return item
        elif lists[mid] < item:
            low = mid+1
        else:
            high = mid-1

    return -1

print(binary_search([1, 2, 3, 5, 10], 10))