class Book:
    def __init__(self, title, author, isbn, genre, quantity):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.genre = genre
        self.quantity = quantity

    def is_available(self):
        return self.quantity > 0

    def update_quantity(self, count):
        self.quantity += count

    def __str__(self):
        return f"{self.title} by {self.author} | ISBN: {self.isbn} | Genre: {self.genre} | Available: {self.quantity}"
