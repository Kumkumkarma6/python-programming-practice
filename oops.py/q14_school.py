# 14. Write a Java program to create a class called "School" with attributes for students, teachers, and classes, 
# and methods to add and remove students and teachers, and to create 
class School:
    def __init__(self):
        self.__students = []
        self.__teachers = []
        self.__classes = []
    def add_student(self, student):
        self.__students.append(student)
        print("Student added successfully")
    def remove_student(self, student):
        if student in self.__students:
            self.__students.remove(student)
            print("Student removed successfully")
        else:
            print("Student does not exist")
    def add_teacher(self, teacher):
        self.__teachers.append(teacher)
        print("Teacher added successfully")
    def remove_teacher(self, teacher):
        if teacher in self.__teachers:
            self.__teachers.remove(teacher)
            print("Teacher removed successfully")
        else:
            print("Teacher does not exist")
    def create_class(self, class_name):
        self.__classes.append(class_name)
        print("Class created successfully")
    def display(self):
        print("Students:", self.__students)
        print("Teachers:", self.__teachers)
        print("Classes:", self.__classes)

obj = School()
obj.add_student("Rahul")
obj.add_student("Priya")
obj.add_teacher("Amit Sir")
obj.add_teacher("Neha Mam")
obj.create_class("Python")
obj.create_class("SQL")
obj.display()
obj.remove_student("Rahul")
obj.remove_teacher("Amit Sir")
obj.display()


