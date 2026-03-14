from .book import Book
from .member import Member

class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self, book):
        self.books[book.isbn] = book

    def register_member(self, member):
        self.members[member.member_id] = member

    def borrow_book(self, member_id, isbn):
        if member_id in self.members and isbn in self.books:
            member = self.members[member_id]
            book = self.books[isbn]

            if book.available and member.borrow_book(isbn):
                book.check_out()
                return True
        return False

    def return_book(self, member_id, isbn):
        if member_id in self.members and isbn in self.books:
            member = self.members[member_id]
            book = self.books[isbn]

            member.return_book(isbn)
            book.return_book()
            return True
        return False