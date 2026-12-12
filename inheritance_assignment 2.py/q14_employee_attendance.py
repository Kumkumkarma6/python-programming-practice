'''
14. Employee Attendance Tracker
Problem Statement

Attendance calculation differs.

Create:

abstract class Employee

Child:

FullTimeEmployee
PartTimeEmployee
ContractEmployee



'''
from abc import ABC,abstractmethod

class Employee(ABC):
    @abstractmethod
    def calculate_salary(self,days):
        pass

class FullTimeEmployee(Employee):
    def __init__(self,name,salary):
        self.__name=name
        self.__salary=salary

    def calculate_salary(self,days):
        return self.__salary

class PartTimeEmployee(Employee):
    def __init__(self,name,per_day_salary):
        self.__name=name
        self.__per_day_salary=per_day_salary

    def calculate_salary(self,days):
        return self.__per_day_salary*days


class ContractEmployee(Employee):
    def __init__(self,name,contract_rate):
        self.__name=name
        self.__contract_rate=contract_rate

    def calculate_salary(self,days):
        return self.__contract_rate*days

full=FullTimeEmployee("Kumkum",30000)
part=PartTimeEmployee("Riya",500)
contract=ContractEmployee("Priya",800)

print("Full Time Salary:",full.calculate_salary(25))
print("Part Time Salary:",part.calculate_salary(15))
print("Contract Salary:",contract.calculate_salary(10))