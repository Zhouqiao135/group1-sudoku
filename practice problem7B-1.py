def is_anagram(word_1, word_2):
    if sorted(word_1) != sorted(word_2):
        print("False")
    else:
        print(True)

is_anagram("dh", "kj")