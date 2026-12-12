'''
Q9. Demonstrate race condition

Create a global variable:
counter = 0



Create two threads that increment the counter 1,000,000 times each.
- Execute without a lock.
- Execute with a lock.
- Compare the results.

'''
from threading import Thread
counter=0
class Race_condition(Thread):
    global counter
    for i in range(100000):
        counter+=1

t1=Race_condition()
t2=Race_condition()


t1.start()
t2.start()

t1.join()
t2.join()

print("counter without lock",counter)



