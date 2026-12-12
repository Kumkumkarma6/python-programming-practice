# Q4. Division (/)

#Create a class Salary with a salary attribute.
#Overload / to divide the salary amount by a given number of months.
class Salary:
    def __init__(self,name,salary):
        self.__name=name
        self.__salary=salary

    def __truediv__(self, month):
        temp_name=self.__name
        temp_salary=self.__salary/month
        temp=Salary(temp_name,temp_salary)
        return temp
    def __str__(self):
        return f"employee name : {self.__name} employe salary : {self.__salary}"
s1=Salary("kumkum",1500000)
s2=12
s3=s1/s2
print(s3)