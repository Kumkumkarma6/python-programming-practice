'''
15. Payment Processing System
Problem Statement

Payment methods process payments differently.

Create:

abstract class Payment

Child:

CreditCard
DebitCard
UPI



'''
from abc import ABC,abstractmethod

class Payment(ABC):
    @abstractmethod
    def process_payment(self,amount):
        pass

class CreditCard(Payment):
    def __init__(self,card_number):
        self.__card_number=card_number

    def process_payment(self,amount):
        if len(self.__card_number)==16:
            print("Credit Card Payment Successful")
            print("Amount Paid:",amount)
        else:
            print("Invalid Credit Card Number")

class DebitCard(Payment):
    def __init__(self,card_number,balance):
        self.__card_number=card_number
        self.__balance=balance

    def process_payment(self,amount):
        if len(self.__card_number)==16 and amount<=self.__balance:
            self.__balance-=amount
            print("Debit Card Payment Successful")
            print("Remaining Balance:",self.__balance)
        else:
            print("Payment Failed")


class UPI(Payment):
    def __init__(self,upi_id,balance):
        self.__upi_id=upi_id
        self.__balance=balance

    def process_payment(self,amount):
        if "@" in self.__upi_id and amount<=self.__balance:
            self.__balance-=amount
            print("UPI Payment Successful")
            print("Remaining Balance:",self.__balance)
        else:
            print("Invalid UPI or Insufficient Balance")

credit=CreditCard("1234567812345678")
debit=DebitCard("1234567812345678",10000)
upi=UPI("kumkum@upi",5000)
credit.process_payment(2000)
debit.process_payment(3000)
upi.process_payment(1500)