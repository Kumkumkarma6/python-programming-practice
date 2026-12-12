'''
36. Payment Interface

Methods:

pay()

Implement:

PayPal

Stripe
Razorpay
'''
from abc import ABC,abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
class PayPal(Payment):
    def __init__(self,amount):
        self.__amount=amount
    def pay(self):
        print(f"{self.__amount} pay using paypal")
class Stripe(Payment):
    def __init__(self,amount):
        self.__amount=amount
    def pay(self):
        print(f"{self.__amount} pay using Stripe")
class Razorpay(Payment):
    def __init__(self,amount):
        self.__amount=amount
    def pay(self):
        print(f"{self.__amount} pay using Razorpay")
payments=[PayPal(5000),Stripe(10000),Razorpay(15000)]
for p in payments:
    p.pay()








