from library_system.book import Book

def test_book_checkout():
    book = Book("Python", "Guido", "123", 2020)
    assert book.check_out() == True
    assert book.available == False