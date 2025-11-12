from src.library import Library
from src.book import Book
from src.borrower import Borrower

def main():
    library = Library()

    while True:
        print("\n=== Library Management System ===")
        print("1. Add Book")
        print("2. Register Borrower")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Search Books")
        print("6. List All Books")
        print("7. List Borrowers")
        print("8. Check Overdue Books")
        print("9. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                title = input("Enter title: ")
                author = input("Enter author: ")
                isbn = input("Enter ISBN: ")
                genre = input("Enter genre: ")
                quantity = int(input("Enter quantity: "))
                library.add_book(Book(title, author, isbn, genre, quantity))

            elif choice == "2":
                name = input("Enter borrower name: ")
                contact = input("Enter contact: ")
                membership_id = input("Enter membership ID: ")
                library.register_borrower(Borrower(name, contact, membership_id))

            elif choice == "3":
                member_id = input("Enter membership ID: ")
                isbn = input("Enter book ISBN: ")
                library.borrow_book(member_id, isbn)

            elif choice == "4":
                member_id = input("Enter membership ID: ")
                isbn = input("Enter book ISBN: ")
                library.return_book(member_id, isbn)

            elif choice == "5":
                keyword = input("Enter title/author/genre to search: ")
                library.search_books(keyword)

            elif choice == "6":
                library.list_books()

            elif choice == "7":
                library.list_borrowers()

            elif choice == "8":
                library.check_overdue_books()

            elif choice == "9":
                print("Goodbye!")
                break
            else:
                print("Invalid option, try again.")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
