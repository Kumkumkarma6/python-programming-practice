'''
9. ATM Machine Simulation
Problem

Design ATM software.

Requirements

Each account should have:

account number
PIN
balance
Functionalities
Login verification
Withdraw
Deposit
Change PIN
Mini statement
Additional Challenge

Lock account after 3 wrong PIN attempts.

Concepts Practiced
encapsulation mindset
validations
object state


'''
class Atm:
    def __init__(self,acc_no,pin,balance):
        self.__account_no=acc_no
        self.__pin=pin
        self.__balance=balance
        self.__transactions=[]
        self.__attempts=0
        self.__is_locked=False
    def deposit(self,amount):
        if amount<=0:
            print("enter valid amount")
        else:
            self.__balance+=amount
            print("your amount deposit succesfully")
        self.__transactions.append(f"Deposited:  {amount}")
    def withdraw(self,amount):
        if amount<=0:
            print("enter valid amount")
        elif amount>self.__balance:
            print("insufficiant amount")
        else:
            self.__balance-=amount
            print("your amount withdraw succesfully")
        self.__transactions.append(f"Withdrawn:  {amount}")
    def set_pin(self, old_pin, new_pin):
        if old_pin != self.__pin:
           print("Incorrect old PIN")
        elif len(str(new_pin)) > 4:
            print("PIN must contain 4 digits")
        else:
           self.__pin = new_pin
           print("PIN changed successfully")
    def mini_statement(self):
        if len(self.__transactions)==0:
            print("no transaction available")
        else:
            print("---- statement ----")
            for transaction in self.__transactions:
                print(transaction)
            print(f"available balance :{self.__balance}")
    def login(self):
      pin=int(input("enter your pin"))
      if self.__is_locked:
        print("Your account is locked")
        return False
      if pin==self.__pin:
          print("Login successful")
          self.__attempts = 0
          return True
      else:
          self.__attempts += 1
          remaining=3 - self.__attempts
          print("Incorrect PIN")
      if self.__attempts == 3:
            self.__is_locked = True
            print("Your account is locked due to 3 incorrect attempts")
      else:
            print("Attempts remaining:", remaining)
            return False
user1=Atm(101,1234,60000)
user1.deposit(5000)
user1.withdraw(3000)
user1.set_pin(1234,595519)
user1.mini_statement()
user1.login()

    


    

