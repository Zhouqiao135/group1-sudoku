def dupe_letter(a):
    p=""
    for item in a:
        if item not in p:
            p+=item
    return p
print(dupe_letter("aabbccef"))