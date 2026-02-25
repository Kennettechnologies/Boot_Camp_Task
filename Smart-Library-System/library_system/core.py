# core.py

from datetime import datetime
from .utils import track_access, permission_check


class Book:
    """Represents a physical book."""

    def __init__(self, title: str, author: str, pages: int):
        self.title = title
        self.author = author
        self.pages = pages
        self.is_borrowed = False

    def __str__(self) -> str:
        """User-friendly representation."""
        return f"{self.title} by {self.author}"

    def __len__(self) -> int:
        """Return number of pages."""
        return self.pages

    def __eq__(self, other) -> bool:
        """Books are equal if title and author match."""
        if not isinstance(other, Book):
            return False
        return self.title == other.title and self.author == other.author


class Library:
    """Represents a collection of books."""

    def __init__(self):
        self._books = []

    def __getitem__(self, index):
        """Makes Library iterable."""
        return self._books[index]

    def __len__(self):
        return len(self._books)

    @permission_check("Admin")
    def add_book(self, book, user_role=None):
        self._books.append(book)
        print(f"Book added: {book}")

    @track_access
    def borrow_book(self, title: str):
        for book in self._books:
            if book.title == title and not book.is_borrowed:
                book.is_borrowed = True
                print(f"You borrowed: {book}")
                return book
        print("Book not available.")
        return None

    @track_access
    def return_book(self, title: str):
        for book in self._books:
            if book.title == title and book.is_borrowed:
                book.is_borrowed = False
                print(f"You returned: {book}")
                return book
        print("Book not found or not borrowed.")
        return None


def borrow_item(item):
    """
    Duck typing example:
    Works with ANY object that has a .title attribute.
    """
    try:
        print(f"Borrowing item: {item.title}")
    except AttributeError:
        raise TypeError("Item must have a 'title' attribute.")