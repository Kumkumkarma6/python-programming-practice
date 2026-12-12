'''
1. Employee Management System
Problem

Create an Employee class to manage employee details.

Requirements

Each employee should have:

employee id
name
department
salary
Functionalities
Display employee details
Increase salary by percentage
Count total employees created using a class variable

Create employee object from a string:

"101-Rahul-IT-50000"

using a class method.

Concepts Practiced
constructor
instance variables
class variables
class method
instance methods

'''
class Employee:
    __count=0
    def __init__(self,id,name,department,salary):
        Employee.__count+=1
        self.__id=id
        self.__name=name
        self.__department=department
        self.__salary=salary
    @classmethod
    def get_count(cls):
        return cls.__count

    @classmethod
    def from_string(cls, data):
        id, name, department, salary = data.split("-")
        return cls(int(id), name, department, float(salary))


    def set_salary(self):
        percent=int(input("enter percent you want to increce salary"))
        self.__salary=self.__salary+(self.__salary*percent/100)
        return self.__salary
    
    def display(self):
        print(f"employee id : {self.__id}")
        print(f"employee name : {self.__name}")
        print(f"employee department : {self.__department}")
        print(f"employee salary : {self.__salary}")

    
e1=Employee(101,"kumkum","SE",100000)
e2=Employee(102,"mina","HR",50000)
e3=Employee(103,"rena","sales",30000)
e4=Employee.from_string("104-Rahul-IT-50000")
print(e1.set_salary())
e1.display()
e4.display()
print(f"total object craeted , {Employee.get_count()}")
