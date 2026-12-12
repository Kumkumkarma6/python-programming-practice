'''

1. Shape Drawing Application
Problem Statement

A drawing app supports multiple shapes.

Create abstract class Shape.

Child:

Circle
Rectangle
Triangle

Each implements:

draw()
area()
'''
from abc import ABC,abstractmethod

class Shape(ABC):
    @abstractmethod
    def draw(self):
        pass

    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self,radius):
        self.__radius=radius

    def draw(self):
        print("Drawing Circle")

    def area(self):
        return 3.14*self.__radius**2

class Rectangle(Shape):
    def __init__(self,length,width):
        self.__length=length
        self.__width=width

    def draw(self):
        print("Drawing Rectangle")

    def area(self):
        return self.__length*self.__width

class Triangle(Shape):
    def __init__(self,base,height):
        self.__base=base
        self.__height=height

    def draw(self):
        print("Drawing Triangle")

    def area(self):
        return 0.5*self.__base*self.__height

circle=Circle(5)
rectangle=Rectangle(10,5)
triangle=Triangle(8,6)
circle.draw()
print("Circle Area:",circle.area())

rectangle.draw()
print("Rectangle Area:",rectangle.area())

triangle.draw()
print("Triangle Area:",triangle.area())