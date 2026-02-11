class Book():
    def __init__(self, book_id, title, author, publication_year):
        self.data = {}

        fields = {
            "id": book_id,
            "title": title,
            "author": author,
            "publication_year": publication_year,
            "isAvailable": "Yes"
        }

        # store dynamically in dictionary
        for key, value in fields.items():
            self.data[key] = value


class TransactionType():

    def __init__(self):
        self.book = {}   # dictionary of books

    # ---------------- ADD BOOK ----------------
    def add_book(self):
        while True:
            bookID = int(input("ENTER BOOK ID: "))
            bookTitle = input("ADD BOOK TITLE: ")
            bookAuthor = input("ADD BOOK AUTHOR: ")
            bookPublicYear = input("ADD PUBLIC YEAR: ")

            book = Book(bookID, bookTitle, bookAuthor, bookPublicYear)

            # get id dynamically from dictionary
            for key, value in book.data.items():
                if key == "id":
                    bookID = value

            self.book[bookID] = book
            print(f"You successfully added {bookTitle} by {bookAuthor}")

            print("\n[1] ADD ANOTHER BOOK")
            print("[2] STOP ADDING")
            choice = input("SELECT: ")

            if choice == "2":
                break

    # ---------------- DISPLAY ----------------
    def display_book(self):
        print("\nALL BOOKS")
        print("------------------")

        if not self.book:
            print("No books stored.")
            return

        for book in self.book.values():
            for key, value in book.data.items():
                print(f"{key}: {value}")
            print("------------------")

    # ---------------- REMOVE ----------------
    def remove_book(self):
        book_id = int(input("Enter book ID to remove: "))

        if book_id in self.book:
            del self.book[book_id]
            print("Book removed.")
        else:
            print("Book not found.")

    # ---------------- BORROW ----------------
    def borrow_book(self):
        book_id = int(input("Enter book ID to borrow: "))

        if book_id in self.book:
            if self.book[book_id].data["isAvailable"]:
                self.book[book_id].data["isAvailable"] = "Yes"
                print("Book borrowed.")
                self.book[book_id].data["isAvailable"] = "No"
            else:
                print("Book already borrowed.")
        else:
            print("Book not found.")

    # ---------------- RETURN ----------------
    def return_book(self):
        book_id = int(input("Enter book ID to return: "))

        if book_id in self.book:
            self.book[book_id].data["isAvailable"] = "Yes"
            print("Book returned.")
        else:
            print("Book not found.")

    # ---------------- MENU CONDITION ----------------
    def condition(self, selected_num):
        if selected_num == 1:
            self.add_book()
        elif selected_num == 2:
            self.remove_book()
        elif selected_num == 3:
            self.borrow_book()
        elif selected_num == 4:
            self.return_book()
        elif selected_num == 5:
            self.display_book()


transactiontype = TransactionType()

while True:
    print("\n[1] ADD BOOK")
    print("[2] REMOVE BOOK")
    print("[3] BORROW BOOK")
    print("[4] RETURN BOOK")
    print("[5] DISPLAY BOOK")
    print("[6] EXIT")

    selected = int(input("SELECT: "))

    if selected == 6:
        print("Goodbye!")
        break

    transactiontype.condition(selected)
