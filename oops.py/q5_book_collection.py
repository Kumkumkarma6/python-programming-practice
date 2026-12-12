'''
5. Write a Java program to create a class called "Book" with attributes for title, author, and ISBN,
 and methods to add and remove books from a collection.
'''
class Book:
    book={}
    def __init__(self,tittle,author,ISBN):
        self.__tittle=tittle
        self.__author=author
        self.__ISBN=ISBN
    
    def add_book(self):
        if self.__ISBN not in Book.book:
            Book.book[self.__ISBN]=self
            print("book add succesfully")
        else:
            print("book isbn alredy exist")
        
    def remove_book(self):
        if self.__ISBN in Book.book:
            Book.book.pop(self.__ISBN)
            print("book removed")
        else:
            print("book not avialable")
        
    def display(self):
       print("Title:", self.__tittle)
       print("Author:", self.__author)
       print("ISBN:", self.__ISBN)

b1=Book("apj","kalam",101)
b2=Book("kuku","kumkum",102)
b3=Book("neet","darbar",103)

b1.add_book()
b2.add_book()
b3.add_book()
b2.remove_book()
#b1.display()
#b2.display()
#b3.display()
print("  available Books:")
for isbn, obj in Book.book.items():
    obj.display()




        