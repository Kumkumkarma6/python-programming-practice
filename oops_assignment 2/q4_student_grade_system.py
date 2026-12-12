'''
4. Student Grade System
Problem

Create a student result management system.

Requirements

Each student should have:

roll number
name
marks in 3 subjects
Functionalities
Calculate total marks
Calculate percentage
Assign grade:
A → 90+
B → 75+
C → 50+
Fail otherwise
Track total students
Concepts Practiced
instance methods
conditional logic in classes
object-based calculations
'''
class student:
    __count=0
    def __init__(self,roll_no,name,marks):
        student.__count+=1
        self.__roll_no=roll_no
        self.__name=name
        self.__marks=marks
    @classmethod
    def get_count(cls):
        return cls.__count
    def calculate_total_marks(self):
        total=0
        for marks in self.__marks.values():
            total+=marks
        return total
    def calculate_percentage(self):
       total = self.calculate_total_marks()
       percentage = (total / 300) * 100
       return percentage
    def assign_grade(self):
       percent = self.calculate_percentage()
       if percent >= 90:
           print("A garde")
       elif percent>=75:
           print("B garde")
       elif percent>=50:
           print("c garde")
       else:
           print("fail")

    def display(self):
        print(f"roll no : {self.__roll_no}")
        print(f"student name  : {self.__name}")
        print(f"marks: {self.__marks}")
s1=student(101,"kumkum",{"maths":90,"hindi":95,"english":87})
s2=student(101,"riddhi",{"maths":80,"hindi":85,"english":97})
s1.display()
print(f"total marsk : {s1.calculate_total_marks()}")
print(f"percentage {s1.calculate_percentage()} %")
s1.assign_grade()
print(f"total students :{student.get_count()}")




    
