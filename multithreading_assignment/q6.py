'''
Q6. Thread with arguments

Create a function that accepts:
- Student name.
- Roll number.
- Marks.
Execute the function using a thread and pass arguments using args.



'''
from threading import Thread
def students(student_name,student_roll_no,marks):
    
    print("student_roll_no",student_roll_no)
    print("student_name",student_name)
    print("marks",marks)

t1=Thread(target=students,args=("kumkum",101,91))
t1.start()
t1.join()
print("main thread complited")