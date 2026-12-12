from threading import Thread,Lock
import time
lock1=Lock()
lock2=Lock()
def first_task():
    lock1.acquire()
    lock2.acquire()
    print("thread 1 executed")

    lock2.release()
    lock1.release()


def second_task():
    lock1.acquire()
    lock2.acquire()
    print("thread 2 executed ")
    lock2.release()
    lock1.release()

t1=Thread(target=first_task)
t2=Thread(target=second_task)

t1.start()
t2.start()

t1.join()
t2.join()

print("complete all task")