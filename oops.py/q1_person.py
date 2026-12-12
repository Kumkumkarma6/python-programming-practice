'''

1. Write a Java program to create a class called "Person" with a name and age attribute. 
Create two instances of the "Person" class, set their attributes using the constructor, 
and print their name and age.



'''
class Person:
    def __init__(self,name,age):
        self.__name=name
        self.__age=age
    def display(self):
        print(f"Name : {self.__name}")
        print(f"age : {self.__age}")
p1=Person("kumkum",21)
p2=Person("riddhi",22)
p1.display()
p2.display()