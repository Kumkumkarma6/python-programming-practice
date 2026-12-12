'''
9. Food Billing System
Problem Statement

Restaurants apply different GST percentages.

Create:

abstract class FoodItem

Child:

VegFood
NonVegFood
Beverage

Rules:

Veg → 5%
NonVeg → 12%
Beverage → 18%


'''
from abc import ABC,abstractmethod

class FoodItem(ABC):
    @abstractmethod
    def calculate_bill(self,price):
        pass

class VegFood(FoodItem):
    def calculate_bill(self,price):
        gst=price*5/100
        return price+gst

class NonVegFood(FoodItem):
    def calculate_bill(self,price):
        gst=price*12/100
        return price+gst

class Beverage(FoodItem):
    def calculate_bill(self,price):
        gst=price*18/100
        return price+gst
veg=VegFood()
nonveg=NonVegFood()
beverage=Beverage()
price=200
print("Veg Food Bill: ",veg.calculate_bill(price))
print("Non Veg Food Bill: ",nonveg.calculate_bill(price))
print("Beverage Bill: ",beverage.calculate_bill(price))