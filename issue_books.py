# issue_books.py

from util import books, issued_books

def issue_book():
    book_name = input("Enter book name to issue: ").strip().upper()
    user_name = input("Enter your name: ").strip()

    if book_name not in books:
        print("Book not available.")
    elif book_name in issued_books:
        print("Book already issued.")
    else:
        issued_books[book_name] = user_name
        print(f"Book '{book_name}' issued to {user_name}.")