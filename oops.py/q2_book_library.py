'''
Book Library
Create a class Book with fields: title, author, and price.
Use setters to assign values and a method to print book details.
'''
class Book:
    def __init__(self,title,author,price):
        self.__title=title
        self.__author=author
        self.__price=price
    def set_title(self,title):
        self.__title=title
    def set_author(self,author):
        self.__author=author
    def set_price(self,price):
        self.__price=price
    def display(self):
        print(f"Book title : {self.__title}")
        print(f"Book author : {self.__author}")
        print(f"Book price : {self.__price} ")
    


b1=Book("The God of small things","Arundhyati roy",1000)
b1.set_title("the guide")
b1.set_author("R.K narayan")
b1.set_price(1500)
b1.display()