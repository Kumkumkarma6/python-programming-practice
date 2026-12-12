'''


5. Online Shopping Discount System
Problem Statement

Different customer types receive different discounts.

Create:

abstract class Customer

Child:

RegularCustomer
PremiumCustomer
VIPCustomer

Rules:

Regular → 5%
Premium → 10%
VIP → 20%

'''

from abc import ABC, abstractmethod

class Customer(ABC):

    @abstractmethod
    def calculate_discount(self):
        pass

class RegularCustomer(Customer):

    def __init__(self, name, product_price):
        self.__name = name
        self.__product_price = product_price
        self.__discount_percent = 5
    def calculate_discount(self):
        return self.__product_price * self.__discount_percent / 100
    def __str__(self):
        return f"Customer: {self.__name}\nProduct Price: ₹{self.__product_price}"

class PremiumCustomer(Customer):
    def __init__(self, name, product_price):
        self.__name = name
        self.__product_price = product_price
        self.__discount_percent = 10
    def calculate_discount(self):
        return self.__product_price * self.__discount_percent / 100
    def __str__(self):
        return f"Customer: {self.__name}\nProduct Price: ₹{self.__product_price}"

class VIPCustomer(Customer):
    def __init__(self, name, product_price):
        self.__name = name
        self.__product_price = product_price
        self.__discount_percent = 20

    def calculate_discount(self):
        return self.__product_price * self.__discount_percent / 100

    def __str__(self):
        return f"Customer: {self.__name}\nProduct Price: ₹{self.__product_price}"
r1 = RegularCustomer("Kumkum", 10000)
p1 = PremiumCustomer("Riya", 10000)
v1 = VIPCustomer("Niya", 10000)

customers = [r1, p1, v1]
for customer in customers:
    discount = customer.calculate_discount()
    print(customer)
    print(f"Discount: ₹{discount}")
    print(f"Final Price: ₹{10000 - discount}")
    
