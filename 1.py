import sys
class Library:
   def __init__(self,available_book):
    self.books=available_book
   def display_books(self):
    print(self.books)
   def borrowed_book(self,book):
    if book in self.books:
        self.books.remove(book)
        return True
    else:
        print("book not found")
        return False
   def return_books(self,book):
        self.books.append(book)
class Student:
    def __init__(self):
        self.borrowed_book=[]
    def request_book(self):
        book=input("enter the book")
        return book
    def return_book(self):
        book=input("enter the book")
        return book
Lib1=Library(["Biology","Physics","Chemistry","Maths","Hindi","English"])
Stu1=Student()
while True:
   print("1.Display the available books")
   print("2.Request the book")
   print("3.Return the book")
   value=int(input("Enter the value"))
   if value==1:
    Lib1.display_books()
   elif value==2:
    book=Stu1.request_book()
    Lib1.borrowed_book(book)
    Stu1.borrowed_book.append(book)
    print(Stu1.borrowed_book)
   elif value==3:
    book=Stu1.return_book()
    Stu1.borrowed_book.remove(book)
    Lib1.return_books(book)
   else:
    sys.exit(0)





    



