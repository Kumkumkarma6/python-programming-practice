'''
4. Student Management

Base class Person.

Derived:

Student
Teacher

Add role-specific methods.
'''

class Person():
    def __init__(self,id,name):
        self.__id=id
        self.__name=name
    def role(self):
        pass
    def get_detils(self):
        return self.__id,self.__name
class Student(Person):
    def __init__(self, id, name):
        super().__init__(id, name)
    def role(self):
        print(f"person role : Student")
    def display_details(self):
        id,name=self.get_detils()
        print(f"id : {id}")
        print(f"name : {name}")
class Teacher(Person):
    def __init__(self, id, name):
        super().__init__(id, name)
    def role(self):
        print("person role : Teacher")
    def display_details(self):
        id,name=self.get_detils()
        print(f"id : {id} ")
        print(f"name : {name}")
    
s1=Student(101,"kumkum")
s1.display_details()
s1.role()
t1=Teacher(1001,"rena")
t1.display_details()
t1.role()

        
