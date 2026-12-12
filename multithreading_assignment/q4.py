'''

Q4. Identify the current thread

Create five threads and print:
- Thread name.
- Thread ID.
- Whether the thread is alive.
- Main thread name.
Use current_thread(), getName() alternatives where appropriate, ident, and is_alive().

'''
from threading import Thread,main_thread,current_thread
def display():
    t=current_thread()
    print("Thread name :",t.name)
    print("Thread ID :",t.ident)
    print("is live :",t.is_alive())
    print("main thread :", main_thread().name)
    
threads=[]

for i in range(5):
    t=Thread(target=display)
    threads.append(t)
    t.start()

for t in threads:
    t.join()
    
