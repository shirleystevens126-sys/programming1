     Books = {}
     Member = {}
     Genre = {}

     def add_book(isbn,title,author,genre,total_copies):
         if isbn in books:
             print("ISBN already exists")
             return
         if genre not in genres:
             print("Invalid genre")
             return
         books[isbn] ={"title":title, "author":author, "genre":genre,
                       "total_copies":total_copies, "available":total_copies}
         print(f"book'{title}'added sucessfully!")

    def add_member(memeber_id,name,email):
        for m in members:
            if m["member_id"] == member_id:
                print("member_id already exists.")
                return
            members.append({"member_id":member_id, "name":name, "email":email,
                            "borrowed_books":[]})
            print(f"member'{nsme}' added sucessfully!")

    def borrow_book(member_id,isbn):
        for m in members:
            if m["member_id"] == member_id:
                if len(m["borrowed_books"])>=3:
                    print("member already borrowed 3 books")
                    return
                if isbn not in books or books [isbn] ["available"] ==0:
                    print("book not available")
                    return
                m["borrowed_books"].append(isbn) books[isbn]["available"]-=1
                print(f"'{books[isbn]['title']}'borrowed successfully!")
                return
            print("member not found.")

    def return_book(member_id,isbn):
        for m in members:
            if m["member_id"] == member_id:
                if isbn in m["borrowed_books"]:

    m["borrowed_books"].remove(isbn) books[isbn]["available"]+=1
      print(f"'{books[isbn]['title']}'returned successfully!)
            return
      print("member did not borrow this book.")
         return
     print("member not found.")








