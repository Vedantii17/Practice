class Book:
    def __init__(self,title):
        self.title = title

class Library:
    def __init__(self):
        self.books=[]

    def addbooks(self,add):
        self.books.append(add)

    def display(self):
        for b in self.books:
            print(b.title)

b=Book("Mind Games")
lib=Library()
lib.addbooks(b)
lib.display()
