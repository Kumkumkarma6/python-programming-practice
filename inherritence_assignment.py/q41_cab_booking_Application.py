'''
41. Cab Booking Application

Features:

User booking
Driver assignment
Fare calculation

Use:

inheritance
abstraction
polymorphism
'''

from abc import ABC,abstractmethod
class CabBooking(ABC):
    @abstractmethod
    def driver(self):
        pass
    @abstractmethod
    def fare(self):
        pass
    def booking_details(self):
        print("booking confrim")

class Minicab(CabBooking):
    def __init__(self,user,pickup,drop,distance):
        self.__user=user
        self.__pickup=pickup
        self.__drop=drop
        self.__distance=distance
        self.__rate=20
    def driver(self):
        print("driver assign : rina")
    def fare(self):
        return self.__distance*self.__rate
class Sedancab(CabBooking):
    def __init__(self,user,pickup,drop,distance):
        self.__user=user
        self.__pickup=pickup
        self.__drop=drop
        self.__distance=distance
        self.__rate=25
    def driver(self):
        print("driver assign : rahul")
    def fare(self):
        return self.__distance*self.__rate
    def booking_details(self):
        return super().booking_details()
cab=Sedancab("kumkum","indore","kargone",150)
print("cab fare :",cab.fare())
cab.driver()
cab .booking_details()

    
        
    