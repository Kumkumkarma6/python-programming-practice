'''
47. School ERP System

Features:

attendance
exams
student records
teacher management '''

from abc import ABC,abstractmethod
class Person(ABC):
    @abstractmethod
    def show_details(self):
        pass
class Student(Person):
    def __init__(self,roll_num,name,age):
        self.__roll_num=roll_num
        self.__name=name
        self.__age=age
    def show_details(self):
        print("name :",self.__name)
        print("roll no.",self.__roll_num)
        print("age :",self.__age)
class Teacher(Person):
    def __init__(self,id,name,age,salary):
        self.__id=id
        self.__name=name
        self.__age=age
        self.__salary=salary

    def assign_subject(self, subject):
        self.__subject = subject
        print(f"{subject} assigned successfully")

    def update_salary(self, new_salary):
        if new_salary <= 0:
            print("Invalid salary")
            return
        self.__salary = new_salary
        print(f"Salary updated successfully :, {self.__salary}")
    def show_details(self):
        print("name :",self.__name)
        print("id :",self.__id)
        print("age :",self.__age)
        #print("Subject:", self.__subject)
        print("Salary:", self.__salary)

class Attendance:
    def __init__(self,student,days):
        self.__student=student
        self.__total_days=days
        self.__present_days=0
        self.__absent_days=0
    def mark_attendance(self,status):

        if self.__present_days + self.__absent_days >= self.__total_days:
            print("Attendance limit reached")
            return
        
        if status.lower()=="present":
            self.__present_days+=1
        elif status.lower()=="absent":
            self.__absent_days+=1
        else:
            print("invalid status")
    def calculate_attendance_percent(self):
        attendance_percent=self.__present_days/self.__total_days*100
        return attendance_percent
class Exam:
    def __init__(self, student, subject, total_marks):
        self.__student=student
        self.__subject=subject
        self.__total_marks=total_marks
        self.__obtained_marks=0

    def add_marks(self, marks):
        if marks < 0 or marks > self.__total_marks:
            print("Invalid marks")
            return
        self.__obtained_marks=marks
        print("Marks added successfully")

    def calculate_percentage(self):
        return (self.__obtained_marks/self.__total_marks)*100

    def show_result(self):
        print("Subject:", self.__subject)
        print("Total Marks:", self.__total_marks)
        print("Obtained Marks:", self.__obtained_marks)
        print("Percentage:", self.calculate_percentage(),"%")
print("student details")
student=Student(101,"kumkum",21)
student.show_details()

print("---teacher details -----")
teacher=Teacher(1001,"rina",35,50000)
teacher.show_details()

print("---student attendance----")
attendance=Attendance(student,25)
attendance.mark_attendance("present")
attendance.mark_attendance("present")
attendance.mark_attendance("absent")
print(attendance.calculate_attendance_percent())

print("----student exam result -----")
exam=Exam(student,"python",100)
exam.add_marks(80)
print(exam.calculate_percentage())
exam.show_result()


    
    




    
        
