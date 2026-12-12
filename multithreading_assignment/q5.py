'''
Q5. Use join()

Create two threads:
- First thread prints numbers 1–10.
- Second thread prints numbers 11–20.
Ensure the main thread waits until both threads finish before printing Main thread completed.

'''
from threading import Thread
def print_first():
    for i in range(1,11):
        print(i)

def print_second():
    for i in range(11,21):
        print(i)

t1=Thread(target=print_first)
t2=Thread(target=print_second)

t1.start()
t2.start()

t1.join()
t2.join()

print("main thread complited")