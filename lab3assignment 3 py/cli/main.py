"""CLI for Library Inventory Manager"""
from library_manager import LibraryInventory, Book
import logging
import sys

def setup_logging():
    logging.basicConfig(level=logging.INFO, format='[%(levelname)s] %(message)s')

def prompt_menu():
    print("\nLibrary Inventory Manager - Menu")
    print("1) Add Book")
    print("2) Issue Book")
    print("3) Return Book")
    print("4) View All Books")
    print("5) Search by Title")
    print("6) Search by ISBN")
    print("7) Exit")

def get_input(prompt):
    try:
        return input(prompt).strip()
    except EOFError:
        return ''

def main():
    setup_logging()
    storage = 'data/catalog.json'
    inv = LibraryInventory(storage)
    while True:
        prompt_menu()
        choice = get_input("Select option (1-7): ")
        if choice == '1':
            title = get_input("Title: ")
            author = get_input("Author: ")
            isbn = get_input("ISBN: ")
            if not title or not author or not isbn:
                print("All fields required.")
                continue
            try:
                inv.add_book(Book(title, author, isbn))
                print("Book added successfully.")
            except ValueError as e:
                print("Error:", e)
        elif choice == '2':
            isbn = get_input("Enter ISBN to issue: ")
            if inv.issue_book(isbn):
                print("Book issued successfully.")
            else:
                print("Book not found or already issued.")
        elif choice == '3':
            isbn = get_input("Enter ISBN to return: ")
            if inv.return_book(isbn):
                print("Book returned successfully.")
            else:
                print("Book not found or not issued.")
        elif choice == '4':
            books = inv.display_all()
            if not books:
                print("No books in catalog.")
            else:
                for b in books:
                    print('-', b)
        elif choice == '5':
            q = get_input("Enter title search term: ")
            res = inv.search_by_title(q)
            if res:
                for b in res:
                    print('-', b)
            else:
                print("No matches.")
        elif choice == '6':
            isbn = get_input("Enter ISBN: ")
            b = inv.search_by_isbn(isbn)
            if b:
                print(b)
            else:
                print("Not found.")
        elif choice == '7':
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice, try again.")

if __name__ == '__main__':
    main()
