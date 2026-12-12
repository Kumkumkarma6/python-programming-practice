'''

Bank Account
Create a class BankAccount with fields: accountNumber, holderName, balance.
Use setters to assign values. Add a method to display balance.


'''
class BankAccount:
    def __init__(self):
        self.__accountNumber=""
        self.__holderName=""
        self.__balance=0
    def set_accountNumber(self,Ac_num):
        self.__accountNumber=Ac_num
    def set_holderName(self,name):
        self.__holderName=name
    def self_balance(self,bal):
        self.__balance=bal
    def display_balance(self):
        
        print(f"Display balance :{self.__balance}")

Acc=BankAccount()
Acc.set_accountNumber("BOT1234")
Acc.set_holderName("kumkum")
Acc.self_balance(50000)
Acc.display_balance()