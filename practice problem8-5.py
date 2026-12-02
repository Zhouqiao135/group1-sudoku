def count_vowels(s):
    vowels = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
    c = 0
    for item in s:
        if item in vowels:
            c = c + 1
    return c


print(count_vowels("PYTHON PROGRAMMING"))