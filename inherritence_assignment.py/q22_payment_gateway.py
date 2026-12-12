'''
22. Payment Gateway

Abstract class Payment.

Derived:

CreditCard
UPI
Wallet

Implement payment processing.
'''
from abc import ABC,abstractmethod
class PaymentGateway(ABC):
    @abstractmethod
    def payment(self,amount):
        pass
class CreditCard(PaymentGateway):
    def payment(self,amount):
        print(f"{amount} payment done with creditcard")
class UPI(PaymentGateway):
    def payment(self,amount):
        print(f"{amount} payment  done with upi")
class Wallet(PaymentGateway):
    def payment(self,amount):
        print(f"{amount} payment done with wallet")
w1=Wallet()
w1.payment(5000)
u1=UPI()
u1.payment(10000)
c1=CreditCard()
c1.payment(20000)