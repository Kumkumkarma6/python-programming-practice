'''
19. Courier Service Pricing
Problem Statement

Pricing depends on package type.

Create:

abstract class Courier

Child:

NormalCourier
ExpressCourier
SameDayCourier



'''
from abc import ABC,abstractmethod

class Courier(ABC):
    @abstractmethod
    def calculate_price(self,weight):
        pass
class NormalCourier(Courier):
    def calculate_price(self,weight):
        price=weight*40
        print("Normal Courier Charges: ",price)
        print("Delivery Time: 5-7 Days")
class ExpressCourier(Courier):
    def calculate_price(self,weight):
        price=weight*80
        print("Express Courier Charges: ",price)
        print("Delivery Time: 2-3 Days")
class SameDayCourier(Courier):
    def calculate_price(self,weight):
        price=weight*120
        print("Same Day Courier Charges:",price)
        print("Delivery Time: Same Day")
normal=NormalCourier()
express=ExpressCourier()
same_day=SameDayCourier()

normal.calculate_price(5)
print()

express.calculate_price(10)

print()

same_day.calculate_price(3)