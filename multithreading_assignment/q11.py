'''

Q11. Multiple threads with one Lock

Create four threads that access a shared list.

Each thread should:
- Acquire a lock.
- Append 5 elements to the list.
- Release the lock.
Verify the final list length.


'''
from threading import Thread,Lock
lock=Lock()
l1=[]
def  task():
    global l1
    lock.acquire()
    for i in range(1,6):
        l1.append(i)
    lock.release()

t1=Thread(target=task)
t2=Thread(target=task)
t3=Thread(target=task)
t4=Thread(target=task)

t1.start()
t2.start()
t3.start()
t4.start()

t1.join()
t2.join()
t3.join()
t4.join()

print("list",len(l1))

print("all thread exceuted")

