
'''Employee Record System
Create a class Employee with private fields: id, name, and salary.
Use setter methods to assign values. Add a method to display employee details.'''
class Employee:
    def __init__(self):
        self.__id=id
        self.__name="name"
        self.__salary="salary"

    def set_id(self,id):
        self.__id=id
    def set_name(self,name):
        self.__name=name
    def self__salary(self,salary):
        self.__salary=salary

    def display(self):
        print(f"employee id : {self.__id}")
        print(f"employee name : {self.__name}")
        print(f"employee salary : {self.__salary}")
emp=Employee()
emp.set_id(101)
emp.set_name("kumkum")
emp.self__salary(1500000)
emp.display()

        

        