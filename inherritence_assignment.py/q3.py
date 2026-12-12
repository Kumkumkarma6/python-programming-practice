'''
3. Employee Management

Base class Employee.

Derived:

Developer
Tester
HR

Calculate salaries differently.
'''
from abc import ABC,abstractmethod
class Employee(ABC):
    @abstractmethod
    def salary(self):
        pass
class Developer(Employee):
    def salary(self,dev_salary,bonus):
        self.__developer_salary=dev_salary
        self.__bonus=bonus
        return self.__developer_salary+self.__bonus
class Tester(Employee):
    def salary(self,tester_sal,bonus):
        self.__tester_sal=tester_sal
        self.__bonus=bonus
        return self.__tester_sal+self.__bonus
class Hr(Employee):
    def salary(self,hr_salary,bonus):
        self.__hr_salary=hr_salary
        self.__bonus=bonus
        return self.__hr_salary+self.__bonus
        
        
dev=Developer()
print(dev.salary(50000,5000))
tes=Tester()
print(tes.salary(40000,3000))
h=Hr()
print(h.salary(30000,2000))
        
