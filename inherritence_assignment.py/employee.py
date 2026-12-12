'''
29. Employee Attendance

Abstract:

Employee

Derived:

FullTimeEmployee
PartTimeEmployee
'''
from abc import ABC,abstractmethod
class Employee(ABC):
    def __init__(self,emp_id ,emp_name):
        self.__emp_id =emp_id
        self.__emp_name=emp_name
        self.__total_working_day=30
    @abstractmethod
    def calculate_salary(self):
        pass
    def dispaly(self):
        print(f"emp_id : {self.__emp_id}")
        print(f"emp_name : {self.__emp_name}")
    def get_total_working_day(self):
        return self.__total_working_day

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, emp_name,montly_sal,working_days):
        super().__init__(emp_id, emp_name)
        self.__montly_sal=montly_sal
        self.__working_days=working_days
    def calculate_salary(self):
        per_day_sal = self.__montly_sal / self.get_total_working_day()
        salary=per_day_sal*self.__working_days
        print("full time emoloyee salary",salary)
    def dispaly(self):
        return super().dispaly()
    
class PartTimeEmployee(Employee):
    def __init__(self, emp_id, emp_name,per_hr_sal,working_hrs):
        super().__init__(emp_id, emp_name)
        self.__per_hr_sal=per_hr_sal
        self.__working_hrs=working_hrs
    def calculate_salary(self):
        salary=self.__per_hr_sal*self.__working_hrs
        print("part time employee sal : ",salary)
    def dispaly(self):
        return super().dispaly()
p1=PartTimeEmployee(111,"rina",200,20)
p1.dispaly()
p1.calculate_salary()
f1=FullTimeEmployee(102,"kumkum",100000,25)
f1.dispaly()
f1.calculate_salary()


        
