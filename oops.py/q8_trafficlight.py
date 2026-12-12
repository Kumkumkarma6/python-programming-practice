# 8. Write a Java program to create class called "TrafficLight" with attributes for color and duration, 
# and methods to change the color and check for red or green.
class TrafficLight:
    def __init__(self,color,duration):
        self.__color=color
        self.__duration=duration
    def set_color(self,col):
        self.__color=col
    def get_color(self):
        return self.__color
    def is_red(self):
        return self.__color== "red"
    def is_green(self):
        return self.__color=="green"

t1=TrafficLight("red",30)
t1.set_color("green")
col=t1.get_color()
print(col)
print(t1.is_red())
print(t1.is_green())