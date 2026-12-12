'''
Tax calculation differs by employee category.

Create:

abstract class TaxPayer

Child:

GovernmentEmployee
PrivateEmployee
Freelancer

'''
from abc import ABC,abstractmethod
class TaxPayer(ABC):
    @abstractmethod
    def calculate_tax(self):
        pass 

class GovernmentEmployee(TaxPayer):
    def __init__(self,employee_name,salary):
        self.__employee_name=employee_name
        self.__salary=salary
    def calculate_tax(self):
        if self.__salary>100000:
            tax=self.__salary*5/100
            return tax
    def employee_details(self):
        print(f"employee name : {self.__employee_name}")
        print(f"salary :{self.__salary}")
        print(f"salary after tax : {self.__salary - self.calculate_tax()}")


class PrivateEmployee(TaxPayer):
    def __init__(self,employee_name,salary):
        self.__employee_name=employee_name
        self.__salary=salary
    def calculate_tax(self):
        if self.__salary>100000:
            tax=self.__salary*7/100
            return tax
    def employee_details(self):
        print(f"employee name : {self.__employee_name}")
        print(f"salary :{self.__salary}")
        print(f"salary after tax : {self.__salary - self.calculate_tax()}")


class Freelancer(TaxPayer):
    def __init__(self,employee_name,salary):
        self.__employee_name=employee_name
        self.__salary=salary
    def calculate_tax(self):
        if self.__salary>100000:
            tax=self.__salary*10/100
            return tax
    def employee_details(self):
        print(f"employee name : {self.__employee_name}")
        print(f"salary :{self.__salary}")
        print(f"salary after tax : {self.__salary - self.calculate_tax()}")

g1=GovernmentEmployee("kumkum",200000)
p1=PrivateEmployee("rina",150000)
f1=Freelancer("gita",500000)
empoyes=[g1,p1,f1]
for i in empoyes:
    i.employee_details()
        


