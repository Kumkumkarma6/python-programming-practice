# 
#10. Write a Java program to create a class called "Student" with a name,
#grade, and courses attributes, and methods to add and remove courses.
class Student:
    def __init__(self,name,grade,course):
        self.__name=name
        self.__grade=grade
        self.__course=course
    def course_add(self,course):
        self.__course.append(course)
    def course_remove(self,course):
        if course in self.__course:
            self.__course.remove(course)
        else:
            print("course not found")
    def display(self):
        print(f"name : {self.__name}")
        print(f"grade :{self.__grade}")
        print(f"course : {self.__course}")



s1=Student("kumkum","A",["python","sql"])
s1.course_add("ML")
s1.course_remove("sql")
s1.display()



    

    
        