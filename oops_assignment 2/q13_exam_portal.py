'''

13. Exam Portal
Problem

Create exam management system.

Requirements

Each exam object:

exam name
total marks
passing marks
Functionalities
Check pass/fail
Calculate grade
Maintain total exams conducted

'''
class ExamPortal:
    __count=0
    def __init__(self,exam_name,total_marks,passing_marks,obtained_marks):
        ExamPortal.__count+=1
        self.__exam_name=exam_name
        self.__total_marks=total_marks
        self.__passing_marks=passing_marks
        self.__obtained_marks=obtained_marks
    @classmethod
    def total_exam_cunducted(cls):
        return cls.__count
    def check_result(self):
        if self.__obtained_marks<0 or self.__obtained_marks>self.__total_marks:
            print("enter valid marks")
        elif self.__obtained_marks<self.__passing_marks :
            print("you are fail " )
        else:
            print("congractulations your pass")
    def calculate_grade(self):
        percent=self.__obtained_marks/self.__total_marks*100
        if percent>=90:
            print("A grade")
        elif percent>=75:
            print("B grade")
        elif percent>=50:
            print("c grade")
        elif percent>=30:
            print("d grade")
        else:
            print("no grade your fail")
e1=ExamPortal("ssc",500,200,300)
e1.check_result()
e1.calculate_grade()
print("total exam conducted :",ExamPortal.total_exam_cunducted())
        