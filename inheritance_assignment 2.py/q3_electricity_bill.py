'''
3. Electricity Bill Generator
Problem Statement

Electricity bills are calculated differently for:

Residential users
Commercial users
Industrial users

Create abstract class ElectricityBill.

Rules

Residential:

Bill=Units×5

Commercial:

Bill=Units×8

Industrial:

Bill=Units×12

Concepts
Runtime polymorphism
Real-world billing logic
'''
from abc import ABC,abstractmethod
class ElectricityBill(ABC):
    @abstractmethod
    def calculate_bill(self):
        pass
class Residential(ElectricityBill):
    def __init__(self,house_no,units):
        self.__house_no=house_no
        self.__units=units
        self.__price=5
    def calculate_bill(self):
        bill=self.__units*self.__price
        return bill
    def __str__(self):
        return f"house no : {self.__house_no}\n units : {self.__units}"
class Commercial(ElectricityBill):
    def __init__(self,house_no,units):
        self.__house_no=house_no
        self.__units=units
        self.__price=8
    def calculate_bill(self):
        bill=self.__units*self.__price
        return bill
    def __str__(self):
        return f"house no : {self.__house_no}\n units : {self.__units}"
class Industrial(ElectricityBill):
    def __init__(self,house_no,units):
        self.__house_no=house_no
        self.__units=units
        self.__price=12
    def calculate_bill(self):
        bill=self.__units*self.__price
        return bill
    def __str__(self):
        return f"house no : {self.__house_no}\n units : {self.__units}"
r1=Residential(101,500)
print(r1)
print(f"electricity bill for residentail user :{r1.calculate_bill()}")
c1=Commercial(102,250)
print(c1)
print(f"electricity bill for commercial user :{c1.calculate_bill()}")
i1=Industrial(102,300)
print(i1)
print(f"electricity bill for industrial user :{r1.calculate_bill()}")

    

    


        

