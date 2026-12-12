'''


18. Report Card Generator
Problem Statement

Different grading systems exist.

Create:

abstract class Student

Child:

SchoolStudent
CollegeStudent

Each generates grades differently.

'''
from abc import ABC,abstractmethod

class Student(ABC):
    @abstractmethod
    def generate_grade(self):
        pass

class SchoolStudent(Student):
    def __init__(self,name):
        self.__name=name

    def generate_grade(self,marks):
        print("School Student:",self.__name)
        if marks>=90:
            print("Grade: A+")
        elif marks>=75:
            print("Grade: A")
        elif marks>=60:
            print("Grade: B")
        elif marks>=40:
            print("Grade: C")
        else:
            print("Grade: Fail")

class CollegeStudent(Student):
    def __init__(self,name):
        self.__name=name

    def generate_grade(self,marks):
        print("College Student:",self.__name)

        if marks>=85:
            print("Grade: O")
        elif marks>=75:
            print("Grade: A")
        elif marks>=65:
            print("Grade: B")
        elif marks>=50:
            print("Grade: C")
        else:
            print("Grade: Fail")

school=SchoolStudent("Kumkum")
college=CollegeStudent("Riya")

school.generate_grade(88)

print()

college.generate_grade(78)