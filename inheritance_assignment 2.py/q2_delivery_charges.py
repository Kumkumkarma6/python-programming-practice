'''
2. Delivery Charge Calculator
Problem Statement

A delivery company calculates delivery charges differently.

Create:

abstract class Delivery

Child classes:

BikeDelivery
TruckDelivery
DroneDelivery

Rules:

Bike → ₹5/km
Truck → ₹15/km
Drone → ₹20/km
Input Example

Distance = 10 km

Expected Output
Bike Delivery Charge = 50
Truck Delivery Charge = 150


'''
from abc import ABC,abstractmethod
class Delivery(ABC):
    @abstractmethod
    def calculate_delivery_charges(self):
        pass
class BikeDelivery(Delivery):
    def __init__(self,bike_num):
        self.__bike_num=bike_num
        self.__distance=10
        self.__charges=5
    def calculate_delivery_charges(self):
        bike_delivery_charges=self.__distance*self.__charges
        return bike_delivery_charges
    def __str__(self):
        return f"bike num :{self.__bike_num} \ndistance :{self.__distance}"
class TruckDelivery(Delivery):
    def __init__(self,truk_num):
        self.__truk_num=truk_num
        self.__distance=10
        self.__charges=15
    def calculate_delivery_charges(self):
        truk_delivery_charges=self.__distance*self.__charges
        return truk_delivery_charges
    def __str__(self):
        return f"truk num :{self.__truk_num} \ndistance :{self.__distance}"
class DroneDelivery(Delivery):
    def __init__(self,dron_num):
        self.__dron_num=dron_num
        self.__distance=10
        self.__charges=20
    def calculate_delivery_charges(self):
        dron_delivery_charges=self.__distance*self.__charges
        return dron_delivery_charges
    def __str__(self):
        return f"dron num :{self.__dron_num} \ndistance :{self.__distance}"


b1=BikeDelivery(2188)
print(b1)
print(f"calculate delivery charges : {b1.calculate_delivery_charges()}")
t1=TruckDelivery(21987)
print(t1)
print(f"calculate delivery charges : {t1.calculate_delivery_charges()}")
d1=DroneDelivery(122)
print(d1)
print(f"calculate delivery charges : {d1.calculate_delivery_charges()}")

        