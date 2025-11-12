class Borrower:
    def __init__(self, name, contact, membership_id):
        self.name = name
        self.contact = contact
        self.membership_id = membership_id
        self.borrowed_books = {} 

    def borrow_book(self, isbn, due_date):
        self.borrowed_books[isbn] = due_date

    def return_book(self, isbn):
        if isbn in self.borrowed_books:
            del self.borrowed_books[isbn]

    def __str__(self):
        return f"{self.name} (ID: {self.membership_id}) | Contact: {self.contact}"
