from library_system.library import Library
from library_system.book import Book
from library_system.member import Member

def test_borrow_book():
    lib = Library()
    book = Book("Python", "Guido", "123", 2020)
    member = Member("Priya", "1")

    lib.add_book(book)
    lib.register_member(member)

    assert lib.borrow_book("1", "123") == True