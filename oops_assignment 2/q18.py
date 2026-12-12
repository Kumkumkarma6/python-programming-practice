'''
18. School Classroom System
Problem

Create classroom system.

Requirements

Classroom should:

maintain student objects
maintain class teacher
Functionalities
Add student
Remove student
Display class strength
Concepts Practiced
object aggregation
collections of objects


'''

class Student:
    def __init__(self,student_id,name):
        self.__student_id=student_id
        self.__name=name
    def get_student_id(self):
        return self.__student_id
    def get_name(self):
        return self.__name
class Teacher:
    def __init__(self,name):
        self.__name=name
    def get_name(self):
        return self.__name
class Classroom:
    def __init__(self,class_name,teacher):
        self.__class_name=class_name
        self.__teacher=teacher
        self.__students=[]
    def add_student(self,student):
        self.__students.append(student)
        print(student.get_name(),"added successfully")
    def remove_student(self,student_id):
        for student in self.__students:
            if student.get_student_id()==student_id:
                self.__students.remove(student)
                print(student.get_name(),"removed successfully")
                return
        print("Student not found")
    def display_strength(self):
        print("Class Strength:",len(self.__students))
    def display_students(self):
        print("\nClass:",self.__class_name)
        print("Class Teacher:",self.__teacher.get_name())
        print("Students:")
        for student in self.__students:
            print(student.get_student_id(),student.get_name())
t1=Teacher("Rahul")
c1=Classroom("Python Batch",t1)
s1=Student(101,"kumkum")
s2=Student(102,"rina")
s3=Student(103,"Riya")
c1.add_student(s1)
c1.add_student(s2)
c1.add_student(s3)
c1.display_students()
c1.display_strength()
c1.remove_student(102)
c1.display_strength()
c1.display_students()
