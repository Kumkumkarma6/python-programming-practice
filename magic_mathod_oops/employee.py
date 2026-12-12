class Employee:
    def __init__(self,name,salary):
        self.__name=name
        self.__salary=salary
    def __add__(self, bonus):
        self.__salary=self.__salary+bonus
        return self
    def __str__(self):
        return f"name : {self.__name}, salary : {self.__salary}"
e1=Employee("kumkum",900000)
e1=e1+5000
print(e1)