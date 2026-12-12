'''

equirements
1. Create a parent class Employee
- Constructor should accept name, emp_id and basic_salary.
- Make all three attributes private.
- Create a method calculate_salary() that returns the basic salary.
- Create __str__() to display employee details.
2. Create a child class Manager
- Inherit from Employee.
- Constructor should also accept bonus.
- Use super() to initialize the parent attributes.
- Override calculate_salary() to return:
\text{Basic Salary} + \text{Bonus}


3. Create a child class Developer
- Inherit from Employee.
- Constructor should also accept overtime_hours and rate_per_hour.
- Use super() to initialize parent attributes.
- Override calculate_salary() to return:
\[
\text{Basic Salary} + (\text{Overtime Hours} \times \text{Rate})
\]

4. Test polymorphism
- Create one Manager and one Developer object.
- Store both objects in a list.
- Use a loop to display each employee's details and calculated salary.
Expected output (example)
Employee: Rahul
ID: 101
Salary: 60000

Employee: Aman
ID: 102
Salary: 55000
'''
class Employee:
    def __init__(self,name,emp_id,salary):
        self.__name=name
        self.__emp_id=emp_id
        self.__salary=salary
    def calculate_salary(self):
        return self.__salary
    def __str__(self):
        return f"name : {self.__name} \n  emp_id : {self.__emp_id} \n salary :{self.__salary}  \n calculate salary :{self.calculate_salary()}"
class Manager(Employee):
    def __init__(self, name, emp_id, salary,bonus):
        super().__init__(name, emp_id, salary)
        self.__bonus=bonus
    def calculate_salary(self):
        return super().calculate_salary()+self.__bonus
class Devloper(Employee):
    def __init__(self, name, emp_id, salary,over_time_hr,rate_per_hr):
        super().__init__(name, emp_id, salary)
        self.__over_time=over_time_hr
        self.__rate_per_hr=rate_per_hr

    def calculate_salary(self):
        return super().calculate_salary()+self.__over_time*self.__rate_per_hr
m1=Manager("kumkum",101,50000,10000)
d1=Devloper("kuku",101,40000,4,500)
e1=[m1,d1]
for i in e1:
    print(i)
    
