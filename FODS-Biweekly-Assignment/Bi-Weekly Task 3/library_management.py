'''
Program: library_management.py
Description: Defines a Book class (isbn, title, author) and a Library
class that manages a collection of Book objects using a Python list.
Includes a method to display all books currently in the collection,
plus a small demo that adds several books and lists them.
'''


class Book:
    """Represents a single book with its core details."""

    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author

    def __str__(self):
        return f"'{self.title}' by {self.author} (ISBN: {self.isbn})"


class Library:
    """Manages a collection of Book objects using a Python list."""

    def __init__(self):
        self.books = []

    def add_book(self, book):
        """Adds a Book object to the collection."""
        self.books.append(book)
        print(f"Added: {book}")

    def display_books(self):
        """Displays all books currently in the library."""
        if not self.books:
            print("The library currently has no books.")
            return

        print("\n--- Library Collection ---")
        for index, book in enumerate(self.books, start=1):
            print(f"{index}. {book}")


def main():
    my_library = Library()

    num_books = int(input("How many books would you like to add? "))

    for i in range(num_books):
        print(f"\nEnter details for Book {i + 1}:")
        isbn = input("  ISBN: ").strip()
        title = input("  Title: ").strip()
        author = input("  Author: ").strip()
        my_library.add_book(Book(isbn, title, author))

    my_library.display_books()


if __name__ == "__main__":
    main()
