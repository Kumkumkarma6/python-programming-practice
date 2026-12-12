'''
5. Library Management System
Problem

Design a library system.

Requirements

Each book should contain:

book id
title
author
availability status
Functionalities
Issue book
Return book
Display availability
Count total books using class variable
Additional Challenge

Prevent issuing already issued books.

Concepts Practiced
object state changes
boolean flags
class variables

'''
class Libraray:
    __count=0
    def __init__(self,id,tittle,author,status):
        Libraray.__count+=1
        self.__id=id
        self.__tittle=tittle
        self.__author=author
        self.__status=status
    @classmethod
    def total_book(cls):
        return cls.__count

    def issue_book(self):
        if self.__status==True:
            self.__status=False
            print("book issued succesfully")
        else:
            print("book alredy issued")

    def return_book(self):
        if self.__status==False:
            self.__status=True
            print("book returrn succesfully")
        else:
            print("book is alredy available")

    def display(self):
        print(f"Book id : {self.__id}")
        print(f"Book tittle : {self.__tittle}")
        print(f"Book author : {self.__author}")
        print(f" Book availability status : {self.__status}")
b1 = Libraray(101, "Motivation", "APJ Abdul Kalam", True)
b1.issue_book()
b1.issue_book()
b1.return_book()
b1.return_book()
b1.display()
print("Total books:", Libraray.total_book())
    