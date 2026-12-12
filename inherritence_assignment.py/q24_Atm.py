'''
24. ATM System
Abstract:

ATM

Derived:

SBIATM
HDFCATM

Implement banking operations.


'''
from abc import ABC,abstractmethod
class ATM(ABC):
    @abstractmethod
    def withdraw(self):
        pass
    @abstractmethod
    def deposit(self):
        pass
    @abstractmethod
    def check_balance(self):
        pass
class SBIATM(ATM):
    def __init__(self,pin,aval_balance):
        self.__pin=pin
        self.__aval_balance=aval_balance
    def withdraw(self,pin,amount):
        if pin!=self.__pin:
            print("enter correct pin")
        else:
            if amount<0:
                print("valid amount")
            elif amount>=self.__aval_balance:
                print("not sufficiant amount")
            else:
                self.__aval_balance-=amount
                print(f"money withdraw succesfully {amount}")
    def deposit(self,pin,amount):
        if pin!=self.__pin:
            print("incorrect pin")
        else:
            if amount<0:
                print("enter valid amount")
            else:
                self.__aval_balance+=amount
                print(f"your money deposit succesfullt ")
    def check_balance(self,pin):
            if pin!=self.__pin:
                print("incorrect pin")
            print(f"your current balance : {self.__aval_balance}")

class HDFCATM(ATM):
    def __init__(self,pin,aval_balance):
        self.__pin=pin
        self.__aval_balance=aval_balance
    def withdraw(self,pin,amount):
        if pin!=self.__pin:
            print("incorrect pin")
        else:
            if amount<0:
                print("invalid amount")
            elif amount>self.__aval_balance:
                print("insufficaint balance")
            elif amount>10000:
                print("you have to pay 50 rs extra enter yes/no")
                n=input("enter yes or no ").lower()
                if n=="yes":
                    self.__aval_balance=self.__aval_balance-amount+50
            
    def deposit(self,pin,amount):
        if pin!=self.__pin:
            print("incorrect pin")
        else:
            if amount<0:
                print("invalid amount")
            else:
                if amount<0:
                     print("enter valid amount")
                else:
                   self.__aval_balance+=amount
                   print(f"your money deposit succesfullt ")
    def check_balance(self,pin):
        if pin!=self.__pin:
            print("incorrect pin")
        else:
            print(f"your current balance  :{self.__aval_balance}")
sbi=SBIATM(234,50000)
sbi.withdraw(234,10000)
sbi.deposit(234,5000)
sbi.check_balance(234)
hdfc=HDFCATM(123,60000)
hdfc.withdraw(123,20000)
hdfc.deposit(123,5000)
hdfc.check_balance(123)

        

        
        
        
        
