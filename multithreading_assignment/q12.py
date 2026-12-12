'''
Q12. Demonstrate RLock

Create a class BankAccount.

Implement:
- deposit()
- withdraw()
- display_balance()
Make withdraw() call display_balance() internally.

Use RLock to avoid deadlock when the same thread acquires the same lock again.

'''
from threading import Thread,RLock
lock=RLock()


class BankAccount:
    def __init__(self):
        self.__balance=10000
    def deposit(self,amount):
        lock.acquire()
        if amount<=0:
            print("invalid amount")
        else:
            self.__balance=self.__balance+amount
        lock.release()
    def withdraw(self,amount):
        lock.acquire()
        if self.__balance>amount:
            self.__balance=self.__balance-amount
        else:
            print("insufficiant amount")

        self.display()
        lock.release()

    def display(self):
        lock.acquire()
        print("balance",self.__balance)
        lock.release()

account=BankAccount()
t1=Thread(target=account.withdraw,args=(3000,))
t2=Thread(target=account.deposit,args=(4000,))
t1.start()
t2.start()
t1.join()
t2.join()

print("all method exceuted")


