from datetime import datetime, timedelta
from src.book import Book
from src.borrower import Borrower


class Library:
    def __init__(self):
        self.books = []
        self.borrowers = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' added successfully.")

    def find_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None

    def search_books(self, keyword):
        found = [book for book in self.books if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower() or keyword.lower() in book.genre.lower()]
        if found:
            for b in found:
                print(b)
        else:
            print("No books found matching that keyword.")

    def register_borrower(self, borrower):
        self.borrowers.append(borrower)
        print(f"Borrower '{borrower.name}' registered successfully.")

    def find_borrower(self, membership_id):
        for borrower in self.borrowers:
            if borrower.membership_id == membership_id:
                return borrower
        return None

    def borrow_book(self, membership_id, isbn):
        borrower = self.find_borrower(membership_id)
        book = self.find_book(isbn)

        if not borrower:
            print("Borrower not found.")
            return
        if not book:
            print("Book not found.")
            return
        if not book.is_available():
            print("Book not available.")
            return

        due_date = datetime.now() + timedelta(days=14)
        borrower.borrow_book(isbn, due_date)
        book.update_quantity(-1)
        print(f"Book '{book.title}' borrowed by {borrower.name}. Due date: {due_date.strftime('%Y-%m-%d')}")

    def return_book(self, membership_id, isbn):
        borrower = self.find_borrower(membership_id)
        book = self.find_book(isbn)

        if not borrower or not book:
            print("Borrower or book not found.")
            return

        if isbn not in borrower.borrowed_books:
            print(f"{borrower.name} has not borrowed this book.")
            return

        borrower.return_book(isbn)
        book.update_quantity(1)
        print(f"Book '{book.title}' returned successfully by {borrower.name}.")

    def check_overdue_books(self):
        today = datetime.now()
        for borrower in self.borrowers:
            for isbn, due_date in borrower.borrowed_books.items():
                if today > due_date:
                    book = self.find_book(isbn)
                    print(f"Overdue: '{book.title}' borrowed by {borrower.name}, was due on {due_date.strftime('%Y-%m-%d')}")

    def list_books(self):
        if not self.books:
            print("No books available.")
        else:
            for book in self.books:
                print(book)

    def list_borrowers(self):
        if not self.borrowers:
            print("No borrowers registered.")
        else:
            for borrower in self.borrowers:
                print(borrower)
