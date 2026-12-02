class Book:
    count = 0

    def __init__(self, title, author):
        self.title = title
        self.author = author
        Book.count += 1
        self.book_id = Book.count

    def get_info(self):
        return f"ID: {self.book_id}, Title: {self.title}, Author: {self.author}"

    def is_classic(title):
        return 'a' in title.lower()

    def get_num_books(cls):
        return cls.count


class FictionBook(Book):
    def __init__(self, title, author, genre):
        super().__init__(title, author)
        self.genre = genre

    def get_info(self):
        return f"ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Genre: {self.genre}"


class NonFictionBook(Book):
    def __init__(self, title, author, subject):
        super().__init__(title, author)
        self.subject = subject

    def get_info(self):
        return f"ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Subject: {self.subject}"