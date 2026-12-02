def binary_search(buses, target):
    start,end = 0,len(buses)-1
    while start<=end:
        mid = (start+end)//2
        if target<buses[mid]:
            end = mid-1
        elif target>buses[mid]:
            start = mid+1
        else:
            return mid
    return -1
print(binary_search([1,2,3,4,5,6,7,8,9], 9))