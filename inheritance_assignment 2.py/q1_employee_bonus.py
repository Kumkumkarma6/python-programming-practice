'''
1. Employee Bonus Calculator
Problem Statement

A company gives bonuses differently based on employee type.

Create:

abstract class Employee
child classes:
Developer
Manager
Intern

Rules:

Developer → 20% bonus
Manager → 35% bonus
Intern → fixed ₹5000 bonus
Requirements

Methods:

calculate_bonus()
display_details()
Concepts
Abstract class
Method overriding
Business logic
'''

from abc import ABC,abstractmethod
class  Employee(ABC):
    @abstractmethod
    def calculate_bonus(self):
        pass
    def display_details(self):
        pass
class Developer(Employee):
    def __init__(self,name,age,salary):
        self.__name=name
        self.__age=age
        self.__salary=salary
    def calculate_bonus(self):
        self.__bonus_percent=20
        bonus_salary=self.__salary*self.__bonus_percent/100
        return bonus_salary
    def display_details(self):
        print("---developer details---")
        print(f"name : {self.__name}")
        print(f"age : {self.__age}")
        print(f"salary :{self.__salary}")
        print(f"salary with bonus :{self.calculate_bonus()+self.__salary}")

class Manager(Employee):
    def __init__(self,name,age,salary):
        self.__name=name
        self.__age=age
        self.__salary=salary
    def calculate_bonus(self):
        self.__bonus_percent=35
        bonus_salary=self.__salary*self.__bonus_percent/100
        return bonus_salary
    def display_details(self):
        print("---Manager details---")
        print(f"name : {self.__name}")
        print(f"age : {self.__age}")
        print(f"salary :{self.__salary}")
        print(f"salary with bonus :{self.calculate_bonus()+self.__salary}")

class Intern(Employee):
    def __init__(self,name,age,salary):
        self.__name=name
        self.__age=age
        self.__salary=salary
    def calculate_bonus(self):
        self.__bonus=5000
        bonus_salary=self.__salary+self.__bonus
        return bonus_salary
    def display_details(self):
        print("---intern details---")
        print(f"name : {self.__name}")
        print(f"age : {self.__age}")
        print(f"salary :{self.__salary}")
        print(f"salary with bonus :{self.calculate_bonus()}")


d1=Developer("kumkum",21,100000)
d1.display_details()
print(f"bonus :{d1.calculate_bonus()}")
m1=Manager("rena",34,200000)
print(f"bonus :{m1.calculate_bonus()}")
m1.display_details()
i1=Intern("niya",19,30000)
print(f"bonus :{i1.calculate_bonus()}")
i1.display_details()
        