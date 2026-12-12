'''
39. Navigation System

Methods:
navigate()

Implement:

GoogleMaps
AppleMaps

'''
from abc import ABC,abstractmethod
class NavigationSystem(ABC):
    @abstractmethod
    def navigate(self,distance):
        pass
class GoogleMaps(NavigationSystem):
    print("--Google Maps--")
    def navigate(self, distance):
        speed=50
        time=distance/speed
        return time
class AppleMaps(NavigationSystem):
    print("---Apple Maps---")
    def navigate(self, distance):
        speed=70
        time=distance/speed
        return time
g1=GoogleMaps()
a1=AppleMaps()
google_time=g1.navigate(100)
Apple_time=a1.navigate(150)
print("google time :",google_time ,"hr")
print("Apple time",Apple_time ,"hr")
    