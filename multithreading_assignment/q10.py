'''
Q10. Implement Lock

Create a bank account class with:
balance = 10000



Create two threads:
- Thread 1 withdraws ₹7000.
- Thread 2 withdraws ₹5000.
Use Lock to prevent inconsistent balance updates.



'''

from threading import Thread,Lock
lock=Lock()
bal=10000
def balance(amount):
    global bal
    lock.acquire()

    if bal>=amount:
        bal=bal-amount
        print("available balance :",bal)
    else:
        print("insufficeint balance")
    lock.release()

t1=Thread(target=balance,args=(7000,))
t2=Thread(target=balance,args=(5000,))

t1.start()
t2.start()

t1.join()
t2.join()

print("final balance",bal)

print("all thread complted")