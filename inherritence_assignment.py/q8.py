'''

8. Online Food Delivery
Parent:
FoodItem
Derived:
Pizza
Burger
Sandwich

Calculate total bill.

'''
class FoodItem:
    def total_bill(self,price,quantity):
        bill=price*quantity
        return bill

class Pizaa(FoodItem):
    def total_bill(self, price, quantity):
        return super().total_bill(price, quantity)
class Burger(FoodItem):
    def total_bill(self, price, quantity):
        return super().total_bill(price, quantity)
class Sandwich(FoodItem):
    def total_bill(self, price, quantity):
        return super().total_bill(price, quantity)
p1=Pizaa()
print(p1.total_bill(500,4))
b1=Burger()
print(b1.total_bill(300,2))
s1=Sandwich()
print(s1.total_bill(400,1))