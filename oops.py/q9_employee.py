# 9.Write a Java program to create a class called "Employee" with a name, salary, and hire date attributes
# ,and a method to calculate years of service.

from datetime import date
class Employee:
    def __init__(self,name,salary,hire_date):
        self.__name=name
        self.__salary=salary
        self.__hire_date=hire_date
    def calculate_service_year(self):
        today=date.today()
        year_of_service=today-self.__hire_date
        return year_of_service
e1=Employee("kumkum",50000,date(2020,12,10))
print(f"year of service : {e1.calculate_service_year()}")


        