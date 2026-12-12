'''
21. Shape Area Calcular

Abstract class Shape.

Derived:

Circle
Rectangle
Triangle

Implement area calculation.


'''
from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def get_area(self):
        pass

class Circle(Shape):
    def get_area(self):
        radius=int(input("enter radius"))
        area=3.14*radius*radius
        print(f"area of circle  : {area}")
class Ractangel(Shape):
    def get_area(self):
        l=int(input("enter the length"))
        w=int(input("enter teh width"))
        area=l*w
        print(f"area of ractangle : {area}")
class Triangle(Shape):
    def get_area(self):
        base=int(input("enetr the base"))
        height=int(input("enter the height"))
        area=0.5*base*height
        print("area of tringle",area)
t1=Triangle()
t1.get_area()
r1=Ractangel()
r1.get_area()
c1=Circle()
c1.get_area()
