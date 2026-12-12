''' 
2. Bank Account Simulation
Problem

Design a banking system using OOP.

Requirements

Each account should contain:

account number
holder name
balance
Functionalities
Deposit money
Withdraw money
Prevent withdrawal if balance insufficient
Display account summary
Maintain bank-wide interest rate as class variable
Add static method to validate minimum balance rule
Concepts Practiced
object state management
static methods
class variables
validations
'''
class Bank:
    __intrest_rate=5
    mini_balance=1000
    def __init__(self,account_no,name,balance):
        self.__account_no=account_no
        self.__name=name
        self.__balance=balance
    @classmethod
    def get_intrest(cls):
        return cls.__intrest_rate
    @staticmethod
    def minimum_balance(balance):
        return balance>=Bank.mini_balance
        
    
    def deposit(self,amount):
        if amount<=0:
            print("enter valid amount")
        else:
            self.__balance=self.__balance+amount
            print("your amount deposit")
    def withdraw(self,amount):
        if amount<=0:
            print("invalid amount")
        elif amount>self.__balance:
            print("insufficiant amount")
        elif not Bank.minimum_balance(self.__balance-amount):
            print("amount must be maintained")
        else:
            self.__balance -= amount
            print("amount withdrawn successfully")
    def display(self):
        print("----- Account summary ------")
        print(f"account_no ,{self.__account_no}")
        print(f"name: {self.__name}")
        print(f"balance : {self.__balance}")

b1 = Bank(101,"Kumkum",10000)
b1.deposit(2000)
b1.withdraw(3000)
b1.display()

print("Interest Rate:", Bank.get_intrest())
