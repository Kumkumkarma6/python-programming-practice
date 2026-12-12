from threading import Thread,Lock
lock=Lock()
counter=0
class RaceCondition(Thread):
    def run(self):
        global counter
        for i in range(100000):
            lock.acquire() 
            counter+=1
            lock.release()


t1=RaceCondition()
t2=RaceCondition()

t1.start()
t2.start()

t1.join()
t2.join()

print("counter with lock",counter)
