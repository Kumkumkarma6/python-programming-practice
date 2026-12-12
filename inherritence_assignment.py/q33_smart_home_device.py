'''

33. Smart Home Devices

Methods:

turn_on()
turn_off()

Implement:

SmartFan
SmartLight
SmartAC

'''
from abc import ABC,abstractmethod
class HomeDevice(ABC):
    @abstractmethod
    def turn_on(self):
        pass
    @abstractmethod
    def turn_off(self):
        pass
class SmartFan(HomeDevice):
    def __init__(self):
        self.__is_on=False
    def turn_on(self):
        if self.__is_on:
            print("fan alredy on")
        else:
            self.__is_on=True
            print("fan turn on")
    def  turn_off(self):
        if not self.__is_on:
            print("fan alredy off")
        else:
            self.__is_on = False
            print("fan turn off")
class  SmartLight(HomeDevice):
    def __init__(self):
        self.__is_on=False
    def turn_on(self):
        if self.__is_on:
            print("smartlight alredy on")
        else:
            self.__is_on=True
            print("smart light turn on")
    def turn_off(self):
        if not self.__is_on:
            print("smart light alredy off")
        else:
            self.__is_on=False
            print("smart light turn off")



class SmartAC(HomeDevice):
    def __init__(self):
        self.__is_on=False
    def turn_on(self):
        if self.__is_on:
            print("smartAC alredy on")
        else:
            self.__is_on=True
            print("smartAC turn on")
    def turn_off(self):
        if not self.__is_on:
            print("smartAC alredy off")
        else:
            self.__is_on=False
            print("smartAC turn off")


devices=[SmartFan(),SmartLight(), SmartAC()]
for d in devices:
    d.turn_on()
    d.turn_off()
        