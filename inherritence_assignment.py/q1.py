'''
1. Animal Sound System

Create parent class Animal and child classes:

Dog
Cat
Cow

Override sound() method.
  '''

class Animal:
    def sound():
        pass
class Dog(Animal):
    def sound(self):
        print("bark")
class Cat(Animal):
    def sound(self):
        print("mewww")
class cow(Animal):
    def sound(self):
        print("Moo")
d1=Dog()
d1.sound()
ca=Cat()
ca.sound()
co=cow()
co.sound()