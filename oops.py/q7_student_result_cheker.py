'''
Student Result Checker
Create a class Student with fields: name, mathMarks, scienceMarks.
Use setters to assign values. Add a method getAverage().

'''
class Student:
    def __init__(self):
        self.__name=""
        self.__mathmarks=0
        self.__sciencemarks=0
    def set_name(self,name):
        self.__name=name
    def set_mathmarks(self,math):
        self.__mathmarks=math
    def set_sciencemarks(self,science):
        self.__sciencemarks=science
    def getAverage(self):
        average=self.__mathmarks+self.__sciencemarks/2
        return average
s1=Student()
s1.set_name("kumkum")
s1.set_mathmarks(80)
s1.set_sciencemarks(90)
average=s1.getAverage()
print(f"average marks of student :{average}")
