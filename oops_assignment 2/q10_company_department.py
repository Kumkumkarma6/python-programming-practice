'''
10. Company Department System
Problem

Create:

Department
Employee

classes.

Requirements

Each department:

has department name
stores employee objects
Functionalities
Add employee to department
Display all employees
Calculate total department salary
Concepts Practiced
object composition
object interaction
storing objects in lists
'''
class Employee:
    def __init__(self, emp_id,name,salary):
        self.__emp_id=emp_id
        self.__name=name
        self.__salary=salary
    def get_salary(self):
      return self.__salary
    def get_name(self):
       return self.__name
class Department:
    def __init__(self,department_name):
        self.__name=department_name
        self.__employee=[]
    def add_employee(self,employee):
        self.__employee.append(employee)
        print("employee added succesfully")
    def total_salary(self):
        total = 0
        for employee in self.__employee:
           total += employee.get_salary()
        return total

    def display(self):
        for employee in self.__employee:
           print(employee.get_name(), employee.get_salary())
emp1 = Employee(101, "Rahul", 25000)
emp2 = Employee(102, "Aman", 30000)
dept = Department("IT")
dept.add_employee(emp1)
dept.add_employee(emp2)
dept.display()
print(dept.total_salary())
    


        