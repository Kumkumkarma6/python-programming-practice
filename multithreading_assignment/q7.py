'''
Q7. Thread using target and class

Implement the same task using two approaches:
1. Thread(target=function)
2. Inheriting from Thread class.

'''
from threading import Thread
def task():
    for i in range(1,6):
        print(i)

t1=Thread(target=task)
t1.start()
t1.join()
print("t1 complited")


class Task(Thread):
    def run(self):
        for i in range(1,6):
            print(i)
t2=Task()
t2.start()
t2.join()
print("main thread executed")