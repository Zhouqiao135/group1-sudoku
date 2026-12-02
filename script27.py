
class WordCounter:
    def __init__(self):
        self.counter = {}

    def add_word(self, word):
        word = word.lower()
        if word not in self.counter:
            self.counter[word] = 1
        else:
            self.counter[word] += 1

    def add_sentence(self, sentence):
        for word in sentence.split():
            self.add_word(word)

    def get_count(self, word):
        return self.counter.get(word.lower(), 0)

    def most_common(self):
        if not self.counter:
            return None
        return max(self.counter, key=self.counter.get)


counter = WordCounter()
counter.add_word("apple")
counter.add_word("banana")
counter.add_word("apple")
counter.add_sentence("Apple orange banana")

print(counter.counter)
print(counter.get_count("APPLE"))
print(counter.most_common())