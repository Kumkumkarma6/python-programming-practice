'''
12. University System
Person
Student(Person)
GraduateStudent(Student)

Add thesis information.

'''
class Person:
    def __init__(self,id,name):
        self.__id=id
        self.__name=name
    def get_detail(self):
        return self.__id,self.__name
    def display(self):
        print("id : ",self.__id)
        print("name :",self.__name)
class Student(Person):
    def __init__(self, id, name,year_of_study):
        super().__init__(id, name)
        self.__year_of_study=year_of_study
    def display(self):
        print("year of study :",self.__year_of_study)
        return super().display()
class GraduateStudent(Student):
    def __init__(self, id, name, year_of_study):
        super().__init__(id, name, year_of_study)
    def display(self):
        return super().display()
s1=Student(101,"kumkum",2026)
g1=GraduateStudent(102,"anshika","passout")
s1.display()
g1.display()

    