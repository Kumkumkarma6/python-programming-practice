'''
Q8. Sleep and execution

Create three threads that print their names five times.

Use time.sleep() with different delays and observe the execution order.


'''
from threading import Thread
import time
class Task(Thread):
    def run(self):
        for i in range(1,6):
            print(self.name)
            time.sleep(1)
t1=Task()
t2=Task()
t3=Task()
t1.start()
time.sleep(5)
t2.start()
time.sleep(8)
t3.start()
time.sleep(2)

t1.join()
t2.join()
t3.join()

print("all thread complited")