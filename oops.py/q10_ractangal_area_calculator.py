'''
Rectangle Area Calculator
Create a class Rectangle with fields: length, width.
Use setters to assign values. Add a method to calculate area.

'''
class Ractangle:
    def __init__(self):
        self.__length=0
        self.__width=0
    def set_length(self,len):
        self.__length=len
    def set_width(self,wid):
        self.__width=wid
    def calculate_area(self):
        area=self.__length*self.__width
        return area
d1=Ractangle()
d1.set_width(6)
d1.set_length(5)
area=d1.calculate_area()
print(f"area of ractangle : {area} m^2")