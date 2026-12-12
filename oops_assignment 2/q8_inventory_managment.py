'''
8. Inventory Management System
Problem

Create product inventory software.

Requirements

Each product should contain:

product id
product name
quantity
price
Functionalities
Add stock
Reduce stock after purchase
Prevent negative stock
Calculate inventory value
Concepts Practiced
arithmetic inside classes
validations
inventory logic
'''
class Inventory:
    def __init__(self,id,name,price,quantity):
        self.__id=id
        self.__name=name
        self.__price=price
        self.__quantity=quantity
    def add_stock(self):
        qnt=int(input("enter quantity you want to stock"))
        if qnt>0:
          self.__quantity+=qnt
          print("you stock added")
        else:
            print("invalid stock quantity")
    def purches(self):
        pur=int(input("enter product qnt you purchesd"))
        if pur>0 and pur<=self.__quantity:
            self.__quantity-=pur
        else:
            print("enter valid purches")
    def calculate_value(self):
        total_value=self.__price*self.__quantity
        print("toatl value",total_value)
    def display(self):
        print(f"product id : {self.__id}")
        print(f"product name : {self.__name}")
        print(f"product price : {self.__price}")
        print(f"product quantity : {self.__quantity}")

i1=Inventory(101,"laptop",50000,2)
i1.add_stock()
i1.purches()
i1.calculate_value()
i1.display()
