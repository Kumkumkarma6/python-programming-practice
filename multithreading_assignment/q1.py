'''
Q1. Create your first thread

Create a program that:
- Creates two threads.
- Thread 1 prints numbers from 1 to 10.
- Thread 2 prints alphabets from A to J.
- Both threads should execute concurrently.

'''
from threading import Thread

class First(Thread):
    def run(self):
        for i in range(1,11):
            print(i)
class Second(Thread):
    def run(self):
        for i in range(65,76):
            print(chr(i))

t1=First()
t2=Second()
t1.start()
t2.start()