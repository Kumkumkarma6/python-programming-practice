'''
25. Ride Booking App

Abstract:

Ride

Derived:

BikeRide
CabRide
AutoRide


Calculate fare.

'''
from abc import ABC,abstractmethod

class Ride(ABC):
    def __init__(self,rider_id,customer_name,distance):
        self.__rider_id=rider_id
        self.__customer_name=customer_name
        self.__distance=distance
    def rider_details(self):
        print(f"rider id : {self.__rider_id}")
        print(f"customer name  : {self.__customer_name}")
        print(f"distance : {self.__distance}")
    def get_distance(self):
        return self.__distance
    @abstractmethod
    def ride_charges(self):
        pass
class BikeRide(Ride):
    def __init__(self, rider_id, customer_name, distance):
        super().__init__(rider_id, customer_name, distance)
    def rider_details(self):
        return super().rider_details()
    def ride_charges(self,charges):
        bike_ride_charges=self.get_distance()*charges
        print(f"Bike ride chaarges : {bike_ride_charges}")
class CabRide(Ride):
    def __init__(self, rider_id, customer_name, distance):
        super().__init__(rider_id, customer_name, distance)
    def rider_details(self):
        return super().rider_details()
    def ride_charges(self,charges):
        car_ride_charges=self.get_distance()*charges
        print(f"Car ride charges : {car_ride_charges}")
class AutoRide(Ride):
    def __init__(self, rider_id, customer_name, distance):
        super().__init__(rider_id, customer_name, distance)
    def rider_details(self):
        return super().rider_details()
    def ride_charges(self,charges):
        Auto_ride_charges=self.get_distance()*charges
        print(f"Auto ride charges : {Auto_ride_charges}")

a1=AutoRide(101,"kumkum",20)
a1.rider_details()
a1.ride_charges(5)
c1=CabRide(123,"rina",40)
c1.rider_details()
c1.ride_charges(10)


        


        
