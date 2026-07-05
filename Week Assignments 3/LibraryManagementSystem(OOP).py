class Book:
    def __init__(self, title, quantity):
        self.title = title
        self.quantity = quantity


class Library:
    def __init__(self):
        self.books = {}          # available books in library
        self.issued_books = {}   # issued books record

    def add_book(self, title, quantity):
        if quantity <= 0:
            print("Quantity must be greater than 0.")
            return

        if title in self.books:
            self.books[title].quantity += quantity
        else:
            self.books[title] = Book(title, quantity)

        print(quantity, "copy/copies of", title, "added successfully.")

    def remove_book(self, title, quantity):
        if title not in self.books:
            print("Book not found!")
            return

        if quantity <= 0:
            print("Quantity must be greater than 0.")
            return

        if quantity > self.books[title].quantity:
            print("Not enough copies available to remove.")
            return

        self.books[title].quantity -= quantity

        if self.books[title].quantity == 0:
            del self.books[title]
            print("All copies of", title, "removed from library.")
        else:
            print(quantity, "copy/copies of", title, "removed successfully.")

    def issue_book(self, title, quantity):
        if title not in self.books:
            print("Book not found!")
            return

        if quantity <= 0:
            print("Quantity must be greater than 0.")
            return

        if quantity > self.books[title].quantity:
            print("Not enough copies available to issue.")
            return

        self.books[title].quantity -= quantity

        # store issued books record
        if title in self.issued_books:
            self.issued_books[title] += quantity
        else:
            self.issued_books[title] = quantity

        print(quantity, "copy/copies of", title, "issued successfully.")

        if self.books[title].quantity == 0:
            print(title, "is now out of stock.")

    def return_book(self, title, quantity):
        if quantity <= 0:
            print("Quantity must be greater than 0.")
            return

        # only allow return if book was issued before
        if title not in self.issued_books:
            print("This book was not issued, so it cannot be returned.")
            return

        if quantity > self.issued_books[title]:
            print("Return quantity is greater than issued quantity.")
            return

        # add returned books back to library
        if title in self.books:
            self.books[title].quantity += quantity
        else:
            self.books[title] = Book(title, quantity)

        # reduce issued count
        self.issued_books[title] -= quantity

        if self.issued_books[title] == 0:
            del self.issued_books[title]

        print(quantity, "copy/copies of", title, "returned successfully.")

    def display_books(self):
        if not self.books:
            print("No books in library.")
        else:
            print("\n-----Available Books-----")
            for book in self.books.values():
                print(book.title, ":", book.quantity)
            print("--------------------------")

    def display_issued_books(self):
        if not self.issued_books:
            print("No books are currently issued.")
        else:
            print("\n-----Issued Books-----")
            for title, qty in self.issued_books.items():
                print(title, ":", qty)
            print("--------------------------")

# Main Program
library = Library()

while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Issue Book")
    print("4. Return Issued Book")
    print("5. Display Available Books")
    print("6. Display Issued Books")
    print("7. Exit")

    choice = input("Enter your choice -> ")

    if choice == "1":
        title = input("Enter book name: ")
        quantity = int(input("Enter quantity: "))
        library.add_book(title, quantity)

    elif choice == "2":
        title = input("Enter book name to remove: ")
        quantity = int(input("Enter quantity to remove: "))
        library.remove_book(title, quantity)

    elif choice == "3":
        title = input("Enter book name to issue: ")
        quantity = int(input("Enter quantity to issue: "))
        library.issue_book(title, quantity)

    elif choice == "4":
        title = input("Enter book name to return: ")
        quantity = int(input("Enter quantity to return: "))
        library.return_book(title, quantity)

    elif choice == "5":
        library.display_books()

    elif choice == "6":
        library.display_issued_books()

    elif choice == "7":
        print("Exiting Library System...")
        break

    else:
        print("Invalid choice! Please try again.")