# 11. Write a Java program to create a class called "Library" with a collection of books and methods to add and remove books.
class Library:
    def __init__(self):
        self.__collection=[]
    def add_book(self,book):
        self.__collection.append(book)
        print("your book is added")
    def remove_book(self,book):
        if book in self.__collection:
            self.__collection.remove(book)
            print("your book is removed")
        else:
            print("book not avialable")
    def display(self):
        print(f"available book :{self.__collection}")
l1=Library()
l1.add_book("python")
l1.add_book("java")
l1.add_book("sql")
l1.remove_book("java")
l1.display()
    
        