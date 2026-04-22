# show_book.py

from util import books

def show_books():
    if not books:
        print("No books available.")
    else:
        print("\nAvailable Books:")
        for i, book in enumerate(books, start=1):
            print(f"{i}. {book}")