'''
11. Company Hierarchy
Person
Employee(Person)
Manager(Employee)

Display company hierarchy.


'''
class Person:
    def __init__(self,id,name):
        self.__id=id
        self.__name=name
    def get_detials(self):
        return self.__id,self.__name
class Employee(Person):
    def __init__(self, id, name,role,salary):
        super().__init__(id, name)
        self.__role=role
        self.__salary=salary
    def display(self):
        id,name=self.get_detials()
        print("id :",id)
        print("name :",name)
        print("role :",self.__role)
        print("slary :",self.__salary)
class Manager(Employee):
    def __init__(self, id, name, role, salary):
        super().__init__(id, name, role, salary)
    def display(self):
        return super().display()

m1=Manager(1011,"kumkum","manager",100000)
m1.display()