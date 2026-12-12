'''
Circle Geometry
Create a class Circle with field radius.
Use a setter to assign radius. Add methods to compute area and circumference.
'''
class Circle:
    def __init__(self):
        self.__radius=0
    def set_radius(self,radius):
        self.__radius=radius
    def compute_area(self):
        area=3.14*self.__radius*self.__radius
        return area
    def compute_circumference(self):
        circumference= 2* 3.14*self.__radius
        return circumference
c1=Circle()
c1.set_radius(10)
print(f"area of circle :{c1.compute_area()}")
print(f"circumference : {c1.compute_circumference()}")