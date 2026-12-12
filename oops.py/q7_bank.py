#7. Write a Java program to create a class called "Bank" with a collection of accounts and methods to add and remove accounts, 
# and to deposit and withdraw money. Also define a class called "Account" to maintain account details of a particular customer.


class Account:
    def __init__(self, accountno, name, balance):
        self.__accountno = accountno
        self.__name = name
        self.__balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Invalid deposit amount")
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
            return False
        elif amount > self.__balance:
            print("Insufficient balance")
            return False
        else:
            self.__balance -= amount
            return True
    def get_acc_no(self):
        return self.__accountno

    def display(self):
        print("Account No:", self.__accountno)
        print("Name:", self.__name)
        print("Balance:", self.__balance)

class Bank:
    def __init__(self):
        self.__Accounts = {}
    def add_account(self, account):
        account_no = account.get_acc_no()
        if account_no not in self.__Accounts:
            self.__Accounts[account_no] = account
            print("Your account created ")
        else:
            print("Account already exists")

    def remove_account(self, accountno):
        if accountno in self.__Accounts:
            self.__Accounts.pop(accountno)
            print("Account is removed")
        else:
            print("Account does not exist")

    def deposit(self, accountno, amount):
        if accountno in self.__Accounts:
            account = self.__Accounts[accountno]
            account.deposit(amount)
            print("Deposit succesfully")
        else:
            print("Account does not exist")

    def withdraw(self, account_no, amount):
        if account_no in self.__Accounts:
            account = self.__Accounts[account_no]
            if account.withdraw(amount):
                print(" withdrawn successfully")
        else:
            print("Account does not exist")

    def display(self):
        if not self.__Accounts:
            print("No accounts available")
        else:
            for account in self.__Accounts.values():
                account.display()
                


a1 = Account(101, "Kumkum", 50000)
a2 = Account(102, "Rahul", 30000)
a3 = Account(103, "Priya", 40000)
b1 = Bank()
b1.add_account(a1)
b1.add_account(a2)
b1.add_account(a3)
print("All Accounts:")
b1.display()
print("Deposit:")
b1.deposit(101, 5000)

print("Withdraw:")
b1.withdraw(102, 2000)

print("Remove Account:")
b1.remove_account(103)

print("Final Accounts:")
b1.display()


    



