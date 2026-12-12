'''

Q13. Demonstrate Deadlock

Create two locks:
lock1 = Lock()lock2 = Lock()



Create two threads:
- Thread 1 acquires lock1 and then tries to acquire lock2.
- Thread 2 acquires lock2 and then tries to acquire lock1.
Observe the deadlock. Then fix it by acquiring locks in a consistent order.



'''
from threading import Thread,Lock
import time
lock1=Lock()
lock2=Lock()
def first_task():
    lock1.acquire()
    print("thread 1 aquire lock1")

    time.sleep(1)

    lock2.acquire()
    print("thread 1 aquire lock2")

    lock2.release()
    lock1.release()


def second_task():
    lock2.acquire()
    print("thread 2 aquires lock2")

    lock1.acquire()
    print("thread 2 aquires lock1 ")
    lock1.release()
    lock2.release()

t1=Thread(target=first_task)
t2=Thread(target=second_task)

t1.start()
t2.start()

t1.join()
t2.join()

print("complete all task")