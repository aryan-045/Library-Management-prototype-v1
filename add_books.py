# add_books.py

from util import books

def add_book():
    book_name = input("Enter the book name to be added: ").strip().upper()
    
    if book_name in books:
        print("Book already exists!")
    else:
        books.append(book_name)
        print(f"Book '{book_name}' added successfully.")