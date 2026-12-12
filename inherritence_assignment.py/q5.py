''' 
5. Banking System

Parent:

BankAccount

Child:

SavingsAccount
CurrentAccount

Implement withdrawal rules.

 '''

class BankAccount():
    def __init__(self,account_num,name):
        self.__account_num=account_num
        self.__name=name
    
    def withdraw(self):
        pass
    def display(self):
        print("account_num ",self.__account_num)
        print("name :",self.__name)
class SavingsAccount(BankAccount):
    def __init__(self, account_num, name,balance):
        super().__init__(account_num, name)
        self.__balance=balance
    def withdraw(self):
        amount=int(input("enter amount ypu want to withdraw : "))
        if amount<=0:
            print("invalid amount")
        elif self.__balance - amount<1000:
            print("reach to limit of save amount")
        else:
             self.__balance-=amount
             return self.__balance

class CurrentAccount(BankAccount):
    def __init__(self, account_num, name, balance):
        super().__init__(account_num, name)
        self.__balance=balance
    def withdraw(self):
        amount=int(input("enter amonut you want to withdraw"))
        if amount<=0:
            print("invalid amount")
        elif self.__balance - amount<3000:
            print("reach to limit of current balance")

        else:
            self.__balance-=amount
            return self.__balance
            
        
        
s1=SavingsAccount(123,"kumkum",50000)
s1.display()
print(f"saving account balance : {s1.withdraw()}")
c1=CurrentAccount(1234,"kumkum",100000)
c1.display()
print(f" current balance : {c1.withdraw()} ")



        


