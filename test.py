def run_test():
    add_book("978-3", "New Book", "Fred Davuid",
             "fiction", "5")
    assert "978-3" in books

    add_member("M003", "Charlie", "charlie@gmail.com")
    assert any(m["member_id"] == "M003" for m in members)

    borrowed_books("M003", "978-1")
    assert "978-1" in [b for m in members
                       if m["member_id"] == "M003"][0]["borrowed_books"]

    print("all tests passed!")

