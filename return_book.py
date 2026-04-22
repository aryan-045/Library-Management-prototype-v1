# return_book.py

from util import issued_books

def return_book():
    book_name = input("Enter book name to return: ").strip().upper()

    if book_name in issued_books:
        user = issued_books.pop(book_name)
        print(f"Book '{book_name}' returned by {user}.")
    else:
        print("This book was not issued.")