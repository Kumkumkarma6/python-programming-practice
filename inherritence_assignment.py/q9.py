'''
9. Library Management

Parent:

LibraryItem

Derived:

Book
Magazine
Newspaper

Implement borrowing system.


'''
class LibraryItem:
    def __init__(self):
        self.__available=True
    def get_avialability(self):
        return self.__available
    def borrow_item(self):
        if self.__available:
            self.__available=False
            print("item borrowed succesgully")
        else:
            print("item alredy borrowed")
    def return_item(self):
        if not self.__available:
            self.__available=True
            print("item return succesfully")
        else:
            print("item noy borrowed")
class Book (LibraryItem):
    def borrow_item(self):
        return super().borrow_item()
    def return_item(self):
        return super().return_item()
class Magazine(LibraryItem):
    def borrow_item(self):
        return super().borrow_item()
    def return_item(self):
        return super().return_item()
class Newspaper(LibraryItem):
    def borrow_item(self):
        return super().borrow_item()
    def return_item(self):
        return super().return_item()
b1=Book()
b1.borrow_item()
m1=Magazine()
m1.borrow_item()
n1=Newspaper()
n1.borrow_item()
b1.return_item()
