'''
7. Cab Fare Calculator
Problem Statement

Cab fares differ based on ride type.

Create:

abstract class Ride

Child:

MiniRide
SedanRide
SUVRide

Rules:

Mini → ₹10/km
Sedan → ₹15/km
SUV → ₹20/km



'''
from abc import ABC,abstractmethod

class Ride(ABC):
    @abstractmethod
    def calculate_fare(self,distance):
        pass
class MiniRide(Ride):
    def calculate_fare(self,distance):
        return distance*10

class SedanRide(Ride):
    def calculate_fare(self,distance):
        return distance*15

class SUVRide(Ride):
    def calculate_fare(self,distance):
        return distance*20

mini=MiniRide()
sedan=SedanRide()
suv=SUVRide()

distance=10

print("Mini Fare: ",mini.calculate_fare(distance))
print("Sedan Fare: ",sedan.calculate_fare(distance))
print("SUV Fare: ",suv.calculate_fare(distance))