from library_system.library import Library
from library_system.book import Book
from library_system.member import Member

library = Library()

while True:
    print("\n1 Add Book")
    print("2 Register Member")
    print("3 Borrow Book")
    print("4 Return Book")
    print("5 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        title = input("Title: ")
        author = input("Author: ")
        isbn = input("ISBN: ")
        year = input("Year: ")

        library.add_book(Book(title, author, isbn, year))

    elif choice == "2":
        name = input("Name: ")
        member_id = input("Member ID: ")

        library.register_member(Member(name, member_id))

    elif choice == "3":
        member_id = input("Member ID: ")
        isbn = input("ISBN: ")

        if library.borrow_book(member_id, isbn):
            print("Book borrowed")
        else:
            print("Borrow failed")

    elif choice == "4":
        member_id = input("Member ID: ")
        isbn = input("ISBN: ")

        if library.return_book(member_id, isbn):
            print("Book returned")

    elif choice == "5":
        break