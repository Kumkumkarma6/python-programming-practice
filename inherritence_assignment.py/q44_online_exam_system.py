'''44. Online Examination System

Features:

Student
Exam
Result

Use abstract classes for exams.'''
from abc import ABC,abstractmethod
class Student:
    def __init__(self,name,roll_num):
        self.__name=name
        self.__roll_num=roll_num

    def get_student_details(self):
        return self.__name,self.__roll_num
class Exam(ABC):
    @abstractmethod
    def cunduct_exam(self,answer):
        pass
class MCQExam(Exam):
    def __init__(self,questions):
        self.__quetions=questions

    def get_total_questions(self):
        return len(self.__quetions)
        
    def cunduct_exam(self, answer):
        score = 0
        for i in range(len(self.__quetions)):
            if answer[i]==self.__quetions[i]:
                score += 1
        return score
class Result:
    def __init__(self,student,exam,answer):
        self.__student=student
        self.__exam=exam
        self.__answer=answer
    def generate_result(self):
        name,roll_num=self.__student.get_student_details()

        total_marks=self.__exam.get_total_questions()
        obtained_marks=self.__exam.cunduct_exam(self.__answer)

        percentage = (obtained_marks / total_marks) * 100

        print("----- EXAM RESULT -----")
        print(f"Name: {name}")
        print(f"Roll No: {roll_num}")
        print(f"Total Marks: {total_marks}")
        print(f"Obtained Marks: {obtained_marks}")
        print(f"Percentage: {percentage}%")

s1=Student("kumkum",101)
quetionts=[1,2,3,4,5]
answers=[1,2,3,5,4]
exam=MCQExam(quetionts)
result=Result(s1,exam,answers)
result.generate_result()
