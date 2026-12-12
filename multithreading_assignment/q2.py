''' Q2. Thread using Thread class

Create a class NumberThread by inheriting from Thread.
- Override the run() method.
- Print numbers from 1 to 20.
- Create and start three objects of this class. '''

from threading import Thread,current_thread
class NumberThread(Thread):
    def run(self):
        for i in range(1,21):
            print(current_thread().name,i)

t1=NumberThread()
t2=NumberThread()
t3=NumberThread()

t1.name="fist thread"
t2.name="second thread"
t3.name="third thread"

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()
print("main thread executed")

