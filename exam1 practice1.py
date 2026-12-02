def min_terms(n):
    total=0
    term=0
    while total<=n:
        term+=1
        total+=(term**term)/(2*term)

    return term

print(min_terms(30))
print(min_terms(100))
print(min_terms(10000))