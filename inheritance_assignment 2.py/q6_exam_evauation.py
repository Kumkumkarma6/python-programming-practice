'''
6. Exam Evaluation System
Problem Statement

Marks are evaluated differently.

Create:

abstract class Exam

Child:

MCQExam
PracticalExam
VivaExam

Each calculates grades differently.


'''
from abc import ABC,abstractmethod

class Exam(ABC):
    @abstractmethod
    def calculate_grade(self):
        pass
class MCQExam(Exam):
    def __init__(self,marks):
        self.__marks=marks
    def calculate_grade(self):
        if self.__marks>=90:
            return "A"
        elif self.__marks>=75:
            return "B"
        elif self.__marks>=60:
            return "C"
        else:
            return "D"
class PracticalExam(Exam):
    def __init__(self,marks):
        self.__marks=marks
    def calculate_grade(self):
        if self.__marks>=85:
            return "A"
        elif self.__marks>=70:
            return "B"
        elif self.__marks>=50:
            return "C"
        else:
            return "D"
class VivaExam(Exam):
    def __init__(self,marks):
        self.__marks=marks
    def calculate_grade(self):
        if self.__marks>=80:
            return "A"
        elif self.__marks>=65:
            return "B"
        elif self.__marks>=40:
            return "C"
        else:
            return "D"
mcq=MCQExam(88)
practical=PracticalExam(76)
viva=VivaExam(55)
print("MCQ Grade:",mcq.calculate_grade())
print("Practical Grade:",practical.calculate_grade())
print("Viva Grade:",viva.calculate_grade())