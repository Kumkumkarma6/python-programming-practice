'''
27. Transport Fare System

Abstract:

Transport

Derived:

Train
Flight
Bus

Implement ticket pricing.

'''
from abc import ABC,abstractmethod
class Transport(ABC):
    def __init__(self,passenger_name):
        self.__passenger_name=passenger_name
    def display(self):
        print(f"passesnger name  : {self.__passenger_name}")
    @abstractmethod
    def tickit_price(self):
        pass
class Train(Transport):
    def __init__(self, passenger_name,tickit_price):
        self.__tickit_price=tickit_price
        super().__init__(passenger_name)
    def display(self):
        super().display()
        print(f"train tickit price : {self.__tickit_price}")
    
    def tickit_price(self):
        return self.__tickit_price
class Flight(Transport):
    def __init__(self, passenger_name,tickit_price):
        super().__init__(passenger_name)
        self.__tickit_price=tickit_price
    def display(self):
        super().display()
        print(f"flight tickit price : {self.__tickit_price}")
    def tickit_price(self):
        return self.__tickit_price
class Bus(Transport):
    def __init__(self, passenger_name,price):
        super().__init__(passenger_name)
        self.__price=price
    def tickit_price(self):
        return self.__price
    def display(self):
        super().display()
        print(F"bus tickit price  : {self.__price}")
t1=Train("kumkum",1000)
t1.tickit_price()
t1.display()
f1=Flight("rina",5000)
f1.tickit_price()
f1.display()

        
        
        

