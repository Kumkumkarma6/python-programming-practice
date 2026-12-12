'''
4. Vehicle Parking Fee System
Problem Statement

Parking fees vary by vehicle type.

Create:

abstract class Vehicle

Child classes:

Bike
Car
Bus

Rules:

Bike → ₹10/hour
Car → ₹30/hour
Bus → ₹50/hour


'''


from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def calculate_parking_fee(self):
        pass
class Bike(Vehicle):
    def __init__(self, bike_num, parking_hours):
        self.__bike_num = bike_num
        self.__parking_hours = parking_hours
        self.__charges = 10
    def calculate_parking_fee(self):
        return self.__parking_hours * self.__charges

    def __str__(self):
        return f"Bike Number: {self.__bike_num}\nParking Hours: {self.__parking_hours}"
    
class Car(Vehicle):
    def __init__(self, car_num, parking_hours):
        self.__car_num = car_num
        self.__parking_hours = parking_hours
        self.__charges = 30
    def calculate_parking_fee(self):
        return self.__parking_hours * self.__charges
    def __str__(self):
        return f"Car Number: {self.__car_num}\nParking Hours: {self.__parking_hours}"

class Bus(Vehicle):
    def __init__(self, bus_num, parking_hours):
        self.__bus_num = bus_num
        self.__parking_hours = parking_hours
        self.__charges = 50
    def calculate_parking_fee(self):
        return self.__parking_hours * self.__charges
    def __str__(self):
        return f"Bus Number: {self.__bus_num}\nParking Hours: {self.__parking_hours}"

b1 = Bike(101, 5)
c1 = Car(202, 5)
bus1 = Bus(303, 5)
vehicles = [b1, c1, bus1]

for vehicle in vehicles:
    print(vehicle)
    print(f"Parking Fee: ₹{vehicle.calculate_parking_fee()}")
    print("-" * 30)
