# 6. Write a Java program to create a class called "Employee" with a name, job title,
#  and salary attributes, and methods to calculate and update salary.
class Employee:
    def __init__(self,name,jobtitle,salary):
        self.__name=name
        self.__jobtitle=jobtitle
        self.__salary=salary
    def calculate_salary(self):
        new_salary=self.__salary+(self.__salary*10/100)
        return new_salary
    def update_salary(self,new_salary):
        self.__salary=new_salary
        return new_salary
    def display(self):
        print(f"name: {self.__name}") 
        print(f"job_title : {self.__jobtitle}")
        print(f"updated_salary: {self.__salary}")
e1=Employee("kumkum","software enginner",100000)
new_salary=e1.calculate_salary()
updated_slry=e1.update_salary(new_salary)
e1.display()
