from library_system.member import Member

def test_member_borrow():
    m = Member("Priya", "1")
    assert m.borrow_book("123") == True