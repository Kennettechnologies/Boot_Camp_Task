# __main__.py

from library_system import Book, Library, borrow_item


def main():
    library = Library()

    # Create books
    book1 = Book("1984", "George Orwell", 328)
    book2 = Book("The Hobbit", "J.R.R. Tolkien", 310)

    # Admin adds books
    library.add_book(book1, user_role="Admin")
    library.add_book(book2, user_role="Admin")

    print("\n--- Iterating Library ---")
    for book in library:
        print(book)

    print("\n--- Borrowing ---")
    library.borrow_book("1984")

    print("\n--- Returning ---")
    library.return_book("1984")

    print("\n--- Duck Typing Test ---")

    class Magazine:
        def __init__(self, title):
            self.title = title

    mag = Magazine("Tech Monthly")
    borrow_item(mag)  # Works because it has .title


if __name__ == "__main__":
    main()