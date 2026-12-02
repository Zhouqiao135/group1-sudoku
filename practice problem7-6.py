def unique_in_order(seq):
    c=[]
    for item in seq:
        if item not in c:
            c.append(item)
    return c
print(unique_in_order("12233"))