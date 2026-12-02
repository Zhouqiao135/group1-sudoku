class WordCounter: # You do not need to modify this class.
    def __init__(self):
        self.word_counts = {}
    def add_word(self, word):
        word = word.lower()
        if word in self.word_counts:
            self.word_counts[word] += 1
        else:
            self.word_counts[word] = 1
    def print_counts(self):
        for word, count in self.word_counts.items():
            print(f"{word}: {count}")

class NonArticleCounter(WordCounter):

    def add_word(self, word):
        if word not in ["a", "an", "the"]:
            super().add_word(word)

    def print_counts(self):
        print("This count excludes 'the', 'a', and 'an'")
        super().print_counts()