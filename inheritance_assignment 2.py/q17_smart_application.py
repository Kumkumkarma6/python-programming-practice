'''

17. Smart Appliance Controller
Problem Statement

Different appliances behave differently.

Create:

abstract class Appliance

Child:

Fan
AC
WashingMachine


'''
from abc import ABC,abstractmethod

class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass
    @abstractmethod
    def turn_off(self):
        pass
class Fan(Appliance):
    def __init__(self,speed):
        self.__speed=speed
    def turn_on(self):
        print("Fan is ON")
        print("Fan Speed:",self.__speed)
    def turn_off(self):
        print("Fan is OFF")
class AC(Appliance):
    def __init__(self,temperature):
        self.__temperature=temperature
    def turn_on(self):
        print("AC is ON")
        print("Temperature:",self.__temperature)
    def turn_off(self):
        print("AC is OFF")
class WashingMachine(Appliance):
    def __init__(self,mode):
        self.__mode=mode
    def turn_on(self):
        print("Washing Machine is ON")
        print("Washing Mode:",self.__mode)
    def turn_off(self):
        print("Washing Machine is OFF")
fan=Fan(3)
ac=AC(24)
washing=WashingMachine("Quick Wash")

fan.turn_on()
fan.turn_off()
ac.turn_on()
ac.turn_off()

washing.turn_on()
washing.turn_off()